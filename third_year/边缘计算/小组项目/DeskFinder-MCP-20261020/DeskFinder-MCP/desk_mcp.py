"""Expose the desktop object database as two read-only Xiaozhi MCP tools."""

import json
import logging
import sys

from fastmcp import FastMCP
from fastmcp.exceptions import ToolError
from fastmcp.tools import ToolResult
from mcp.types import TextContent, ToolAnnotations

from desk_database import (
    DatabaseQueryError, configured_database_and_aliases, normalize_class_name,
)


if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger("DeskFinder")

mcp = FastMCP(
    "DeskFinder",
    instructions=(
        "你是桌面寻物助手。查找位置必须调用工具，不得凭空编造。"
        "问桌面上有哪些东西时调用 list_objects，默认包含可见与可能被遮挡物品，分别说明哪些直接可见、哪些可能被遮挡。"
        "只有明确要求直接可见物品时才传 include_non_visible=false；只有要求全部记忆或丢失记录时才传 include_lost=true。"
        "VISIBLE 使用 position；OCCLUDED 使用 last_position 和 occluded_by，必须说可能被遮挡；"
        "LOST 只说明最后位置和目前无法确认；object 为 null 表示没有记录。"
        "工具错误表示查询服务不可用，不代表没有记录。confidence 不是严格概率，即使为1也不能把遮挡推断说成事实。"
        "TOP/BOTTOM/CENTER 分别指桌面上部/下部/中部，LEFT/RIGHT 指左/右。"
        "last_seen 的时间基准尚未确认，不得将它换算为现实日期或距今多久。"
        "使用简洁自然的中文，不朗读对象ID、内部枚举、可信度数值或状态原因。"
    ),
)
READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True)


def _json_result(payload: dict) -> ToolResult:
    # One compact JSON text avoids sending the same snapshot twice as text and
    # structuredContent, which matters for Xiaozhi's small tool response budget.
    return ToolResult(content=[TextContent(
        type="text", text=json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
    )])


@mcp.tool(annotations=READ_ONLY, output_schema=None)
def find_object(class_name: str) -> ToolResult:
    """查询桌面指定类别物品的最新状态；用户问“钥匙在哪里”“书在哪”时必须调用。

    class_name 使用 B 的小写英文类别名：key 是钥匙，book 是书；也接受配置过的中文别名。
    返回 object 为 null 表示从未记录该类别。VISIBLE 报告当前 position；OCCLUDED
    报告 last_position 及可能的遮挡物 occluded_by；LOST 只能说明最后位置、当前无法确认。
    无论 confidence 多高，遮挡都只能表述为“可能”。出错不能回答为没找到。
    """
    try:
        database, aliases = configured_database_and_aliases()
        canonical = normalize_class_name(class_name, aliases)
        result = database.find_object(canonical)
    except DatabaseQueryError as exc:
        logger.warning("find_object failed: %s", exc)
        raise ToolError(str(exc)) from exc
    logger.info("find_object class_name=%s result=%s", canonical, json.dumps(result, ensure_ascii=False))
    return _json_result(result)


@mcp.tool(annotations=READ_ONLY, output_schema=None)
def list_objects(include_non_visible: bool = True, include_lost: bool = False) -> ToolResult:
    """查询桌面物品的最新列表。问“桌面上有什么/有哪些东西”时使用默认参数，包含可见和可能被遮挡的物品。

    回答必须区分 VISIBLE 的直接可见物品和 OCCLUDED 的可能被遮挡物品，说明已知的遮挡物。
    只有明确问“直接能看见哪些物品”才传 include_non_visible=false。默认排除 LOST，不能确认它仍在桌面上。
    问“系统记住了哪些物品/包括丢失的”时传 include_non_visible=true、include_lost=true，
    返回三种状态的当前记录，不是逐帧历史。objects=[] 表示没有符合条件的记录。遮挡和丢失必须保留不确定性，
    不得把 last_position 当成确认的当前位置；出错表示服务不可用，不是桌面为空。
    """
    try:
        database, _ = configured_database_and_aliases()
        result = database.list_objects(include_non_visible, include_lost)
    except DatabaseQueryError as exc:
        logger.warning("list_objects failed: %s", exc)
        raise ToolError(str(exc)) from exc
    logger.info("list_objects include_non_visible=%s include_lost=%s result=%s", include_non_visible, include_lost, json.dumps(result, ensure_ascii=False))
    return _json_result(result)


if __name__ == "__main__":
    mcp.run(transport="stdio")
