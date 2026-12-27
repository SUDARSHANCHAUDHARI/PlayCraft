import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parent.parent / "hooks" / "pre-release-check.sh"
BASH = shutil.which("bash")

FIRES = [
    "./gradlew bundleRelease",
    "cd app && ./gradlew :app:assembleProdRelease --info",
    "/opt/sdk/build-tools/36.0.0/apksigner sign app.apk",
    "jarsigner app.aab key",
]
SILENT = ["ls", "./gradlew assembleDebug", "grep bundleRelease docs/", "echo apksigner"]


def run(command, path=None):
    env = {"PATH": path or os.environ.get("PATH", os.defpath)}
    event = json.dumps({"tool_name": "Bash", "tool_input": {"command": command}})
    return subprocess.run([BASH, str(HOOK)], input=event, capture_output=True, text=True, env=env)


class PreReleaseHook(unittest.TestCase):
    def check(self, path=None):
        for command in FIRES:
            with self.subTest(command=command):
                result = run(command, path)
                self.assertEqual(result.returncode, 0)
                self.assertEqual(list(json.loads(result.stdout)), ["systemMessage"])
        for command in SILENT:
            with self.subTest(command=command):
                result = run(command, path)
                self.assertEqual((result.returncode, result.stdout), (0, ""))

    @unittest.skipUnless(shutil.which("jq"), "jq not installed")
    def test_with_jq(self):
        self.check()

    def test_without_jq(self):
        with tempfile.TemporaryDirectory() as tools:
            for tool in ("cat", "grep"):
                os.symlink(shutil.which(tool), Path(tools) / tool)
            self.check(tools)


if __name__ == "__main__":
    unittest.main()
