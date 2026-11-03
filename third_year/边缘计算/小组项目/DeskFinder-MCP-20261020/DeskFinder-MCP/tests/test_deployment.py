"""Preflight checks run against temporary copies and never contact the cloud."""

from contextlib import closing
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DeploymentTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix='desk deploy ')
        self.addCleanup(self.directory.cleanup)
        self.database = Path(self.directory.name) / '实时 数据库.db'
        shutil.copyfile(ROOT / 'demo_object_memory.db', self.database)

    def check(self, endpoint='wss://127.0.0.1:1/mcp/?token=local-test-only'):
        return subprocess.run(
            [sys.executable, str(ROOT / 'check_environment.py')],
            env={**os.environ, 'DESK_DB_PATH': str(self.database), 'MCP_ENDPOINT': endpoint, 'PYTHONUTF8': '1'},
            capture_output=True, text=True, encoding='utf-8', timeout=25,
        )

    def update(self, sql):
        with closing(sqlite3.connect(self.database)) as connection:
            connection.execute(sql)
            connection.commit()

    def test_valid_database_with_unicode_and_spaces(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('READY', result.stdout)
        self.assertNotIn('local-test-only', result.stdout + result.stderr)

    def test_invalid_endpoint_is_rejected_without_echoing_it(self):
        result = self.check('secret-invalid-endpoint')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('MCP_ENDPOINT', result.stderr)
        self.assertNotIn('secret-invalid-endpoint', result.stdout + result.stderr)

    def test_missing_database_is_not_created(self):
        self.database.unlink()
        result = self.check()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.database.exists())

    def test_incompatible_schema_is_rejected(self):
        self.update('ALTER TABLE objects RENAME COLUMN occluded_by TO different_field')
        self.assertNotEqual(self.check().returncode, 0)

    def test_malformed_occluded_record_is_rejected(self):
        self.update("UPDATE objects SET occluded_by='broken' WHERE class_name='key'")
        self.assertNotEqual(self.check().returncode, 0)

    def test_unknown_state_cannot_silently_disappear_from_preflight(self):
        self.update("UPDATE objects SET state='ObjectStatus.VISIBLE' WHERE class_name='book'")
        self.assertNotEqual(self.check().returncode, 0)
