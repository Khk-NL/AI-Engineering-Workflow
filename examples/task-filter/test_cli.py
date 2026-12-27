import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CommandTests(unittest.TestCase):
    def invoke(self, data):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tasks.json"
            path.write_text(data, encoding="utf-8")
            return subprocess.run([sys.executable, Path(__file__).with_name("tasks.py"), path],
                                  capture_output=True)

    def test_mixed(self):
        result = self.invoke('[{"name":"丙","active":true},{"name":"乙","active":false},{"name":"甲"}]')
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), [{"name":"丙","active":True},{"name":"甲"}])

    def test_empty(self):
        self.assertEqual(json.loads(self.invoke("[]").stdout), [])

    def test_invalid(self):
        for data in ("{", "{}", "[1]", '[{"active":"false"}]', '[{"active":0}]'):
            with self.subTest(data=data):
                result = self.invoke(data)
                self.assertEqual(result.returncode, 2)
                self.assertTrue(result.stderr)
                self.assertEqual(result.stdout, b"")
