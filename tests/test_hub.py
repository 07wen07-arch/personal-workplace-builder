import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

HUB = Path(__file__).resolve().parents[1] / "skills/personal-workplace-builder/scripts/hub.py"


class HubTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.home = self.root / "中心"
        self.run_hub("init")

    def run_hub(self, *args, success=True):
        result = subprocess.run([sys.executable, HUB, "--home", self.home, *args],
                                capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def test_register(self):
        app = self.root / "入口.html"
        app.write_text("ok", encoding="utf-8")
        args = ["register", "study", "--name", "</script>阅读", "--category", "教育",
                "--data", "local", "--entry", app, "--version"]
        self.run_hub(*args, "1")
        self.run_hub(*args, "2", success=False)
        self.run_hub(*args, "2", "--update")
        self.run_hub("init")
        data = json.loads((self.home / "registry.json").read_text(encoding="utf-8"))
        self.assertEqual(list(data), ["study"])
        self.assertEqual(data["study"]["version"], "2")
        self.assertNotIn("</script>阅读", (self.home / "index.html").read_text(encoding="utf-8"))
        app.unlink()
        self.run_hub(*args, "3", "--update", success=False)
        self.assertEqual(data, json.loads((self.home / "registry.json").read_text(encoding="utf-8")))

    def test_backup(self):
        source = self.root / "notes"
        source.mkdir()
        (source / "a.txt").write_bytes(b"hello")
        self.run_hub("backup", "study", source)
        with zipfile.ZipFile(next(self.home.rglob("*.zip"))) as z:
            self.assertEqual(z.read("a.txt"), b"hello")
        self.run_hub("backup", "../bad", source, success=False)
        self.run_hub("backup", "study", self.home, success=False)
