"""Behavior checks use disposable database copies, never B's supplied file."""

import asyncio
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile
import unittest

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from desk_database import DatabaseQueryError, FIELDS, ObjectDatabase, normalize_class_name


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DB = ROOT / "demo_object_memory.db"


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.path = Path(self.temporary.name) / "objects with spaces.db"
        shutil.copyfile(SOURCE_DB, self.path)
        self.database = ObjectDatabase(self.path)

    def update(self, sql, parameters=()):
        connection = sqlite3.connect(self.path)
        try:
            connection.execute(sql, parameters)
            connection.commit()
        finally:
            connection.close()

    def test_find_decodes_occluder_and_projects_contract_fields(self):
        result = self.database.find_object("key")["object"]
        self.assertEqual(set(result), set(FIELDS))
        self.assertEqual(result["state"], "OCCLUDED")
        self.assertIsNone(result["position"])
        self.assertEqual(result["last_position"], "CENTER_RIGHT")
        self.assertEqual(result["occluded_by"], {"object_id": "book_01", "class_name": "book"})
        self.assertEqual(result["last_seen"], 1300.4)

    def test_no_history_is_null(self):
        self.assertEqual(self.database.find_object("watch"), {"object": None})

    def test_default_visible_and_all_filters(self):
        self.assertEqual([obj["class_name"] for obj in self.database.list_objects()["objects"]], ["book", "key"])
        visible = self.database.list_objects(False)["objects"]
        self.assertEqual([obj["class_name"] for obj in visible], ["book"])
        self.assertEqual([obj["class_name"] for obj in self.database.list_objects(True)["objects"]], ["book", "key"])

    def test_committed_changes_are_read_on_next_query(self):
        self.assertEqual(self.database.find_object("key")["object"]["state"], "OCCLUDED")
        self.update("UPDATE objects SET state='VISIBLE', position='TOP_LEFT', last_position='TOP_LEFT', occluded_by=NULL WHERE class_name='key'")
        result = self.database.find_object("key")["object"]
        self.assertEqual(result["state"], "VISIBLE")
        self.assertEqual(result["position"], "TOP_LEFT")
        self.assertEqual(len(self.database.list_objects()["objects"]), 2)

    def test_lost_is_preserved_and_not_reported_as_no_history(self):
        self.update("UPDATE objects SET state='LOST', occluded_by=NULL WHERE class_name='key'")
        self.assertEqual(self.database.find_object("key")["object"]["state"], "LOST")
        self.assertEqual(len(self.database.list_objects()["objects"]), 1)
        self.assertEqual(len(self.database.list_objects(True)["objects"]), 1)
        self.assertEqual(len(self.database.list_objects(True, True)["objects"]), 2)

    def test_lost_filter_is_independent_of_occluded_filter(self):
        self.update("UPDATE objects SET state='LOST', position=NULL, occluded_by=NULL WHERE class_name='book'")
        self.assertEqual([obj["class_name"] for obj in self.database.list_objects()["objects"]], ["key"])
        self.assertEqual(self.database.list_objects(False), {"objects": []})
        self.assertEqual([obj["class_name"] for obj in self.database.list_objects(False, True)["objects"]], ["book"])
        self.assertEqual(len(self.database.list_objects(True, True)["objects"]), 2)

    def test_list_flags_must_be_boolean(self):
        with self.assertRaises(DatabaseQueryError):
            self.database.list_objects("true")
        with self.assertRaises(DatabaseQueryError):
            self.database.list_objects(include_lost="true")

    def test_read_while_b_has_uncommitted_update(self):
        writer = sqlite3.connect(self.path)
        try:
            writer.execute("BEGIN IMMEDIATE")
            writer.execute("UPDATE objects SET state='LOST', occluded_by=NULL WHERE class_name='key'")
            self.assertEqual(self.database.find_object("key")["object"]["state"], "OCCLUDED")
            writer.commit()
            self.assertEqual(self.database.find_object("key")["object"]["state"], "LOST")
        finally:
            writer.close()

    def test_empty_database_returns_empty_objects(self):
        self.update("DELETE FROM objects")
        self.assertEqual(self.database.list_objects(), {"objects": []})
        self.assertEqual(self.database.list_objects(True), {"objects": []})

    def test_reads_do_not_modify_database(self):
        before = hashlib.sha256(self.path.read_bytes()).hexdigest()
        self.database.find_object("key")
        self.database.list_objects(True)
        self.assertEqual(hashlib.sha256(self.path.read_bytes()).hexdigest(), before)

    def test_missing_database_is_error_and_is_not_created(self):
        missing = self.path.parent / "missing.db"
        with self.assertRaises(DatabaseQueryError):
            ObjectDatabase(missing).find_object("key")
        self.assertFalse(missing.exists())

    def test_wrong_schema_is_error(self):
        self.update("DROP TABLE objects")
        with self.assertRaises(DatabaseQueryError):
            self.database.list_objects()

    def test_duplicate_class_is_error(self):
        self.update("UPDATE objects SET class_name='key' WHERE object_id='book_01'")
        with self.assertRaises(DatabaseQueryError):
            self.database.find_object("key")
        with self.assertRaises(DatabaseQueryError):
            self.database.list_objects(True)

    def test_invalid_occluder_and_inconsistent_state_are_errors(self):
        self.update("UPDATE objects SET occluded_by='not json' WHERE class_name='key'")
        with self.assertRaises(DatabaseQueryError):
            self.database.find_object("key")
        self.update("UPDATE objects SET occluded_by=NULL, position='CENTER' WHERE class_name='key'")
        with self.assertRaises(DatabaseQueryError):
            self.database.find_object("key")

    def test_invalid_state_is_error(self):
        self.update("UPDATE objects SET state='UNKNOWN' WHERE class_name='key'")
        with self.assertRaises(DatabaseQueryError):
            self.database.find_object("key")

    def test_aliases_and_parameterized_queries(self):
        self.assertEqual(normalize_class_name(" 钥匙 ", {"钥匙": "key"}), "key")
        self.assertEqual(normalize_class_name(" BOOK ", {}), "book")
        attack = "key' OR 1=1 --"
        self.assertEqual(self.database.find_object(attack), {"object": None})
        with self.assertRaises(DatabaseQueryError):
            normalize_class_name(attack, {})
        self.assertEqual(len(self.database.list_objects(True)["objects"]), 2)

    def test_mcp_discovery_calls_live_updates_and_error_semantics(self):
        async def check():
            parameters = StdioServerParameters(
                command=sys.executable,
                args=[str(ROOT / "desk_mcp.py")],
                env={**os.environ, "DESK_DB_PATH": str(self.path), "PYTHONUTF8": "1"},
            )
            async with stdio_client(parameters) as (read, write):
                async with ClientSession(read, write) as session:
                    initialized = await session.initialize()
                    self.assertEqual(initialized.serverInfo.name, "DeskFinder")
                    tools = (await session.list_tools()).tools
                    self.assertEqual({tool.name for tool in tools}, {"find_object", "list_objects"})
                    for tool in tools:
                        self.assertTrue(tool.annotations.readOnlyHint)
                    listing = next(tool for tool in tools if tool.name == "list_objects")
                    self.assertEqual(listing.inputSchema["properties"]["include_non_visible"]["default"], True)
                    self.assertEqual(listing.inputSchema["properties"]["include_lost"]["default"], False)

                    async def call(name, arguments):
                        response = await session.call_tool(name, arguments)
                        self.assertFalse(response.isError)
                        self.assertIsNone(response.structuredContent)
                        self.assertLessEqual(len(response.model_dump_json(by_alias=True, exclude_none=True).encode("utf-8")), 1024)
                        payload = json.loads(next(item.text for item in response.content if item.type == "text"))
                        print("MCP PASS:", name, arguments, "=>", json.dumps(payload, ensure_ascii=False))
                        return payload

                    self.assertEqual((await call("find_object", {"class_name": "钥匙"}))["object"]["state"], "OCCLUDED")
                    self.assertEqual(await call("find_object", {"class_name": "watch"}), {"object": None})
                    self.assertEqual(len((await call("list_objects", {}))["objects"]), 2)
                    self.assertEqual(len((await call("list_objects", {"include_non_visible": False}))["objects"]), 1)
                    self.assertEqual(len((await call("list_objects", {"include_non_visible": True}))["objects"]), 2)
                    self.update("UPDATE objects SET state='LOST', occluded_by=NULL WHERE class_name='key'")
                    self.assertEqual((await call("find_object", {"class_name": "key"}))["object"]["state"], "LOST")
                    self.assertEqual(len((await call("list_objects", {}))["objects"]), 1)
                    self.assertEqual(len((await call("list_objects", {"include_lost": True}))["objects"]), 2)
                    self.path.unlink()
                    failure = await session.call_tool("find_object", {"class_name": "key"})
                    self.assertTrue(failure.isError)
                    self.assertIn("无法读取物品数据库", next(item.text for item in failure.content if item.type == "text"))
                    self.assertFalse(self.path.exists())

        asyncio.run(asyncio.wait_for(check(), timeout=40))


if __name__ == "__main__":
    unittest.main()
