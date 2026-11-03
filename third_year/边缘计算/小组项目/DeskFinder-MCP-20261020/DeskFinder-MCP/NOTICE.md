# 来源与交付范围

- `desk_mcp.py`、`desk_database.py`：本项目 C 模块，提供两个只读查询工具。
- `mcp_pipe.py`：复制自官方示例仓库 https://github.com/78/mcp-calculator ，本地检出的提交为 `c537f71d61fd73b47d6c8955b5df6d3721acf4e4`；本交付包未修改桥接程序。
- `b_to_c_interface.json`、`README_B_TO_C.md`：团队接口，列表语义版本 1.1。
- `requirements.txt`：从已通过本项目 MCP 测试的 Windows Python 3.12 环境导出的固定依赖版本。此包面向 Windows，不能直接用于 Linux/macOS。
- 演示数据库通过 SQLite backup 导出一致快照，仅用于测试，不代表实时桌面。数据库配置默认留空，必须显式选择组员电脑上的真实数据库。
- 不包含原电脑的 `.env`、接入令牌、虚拟环境、运行日志、进程记录或 Git 历史。
