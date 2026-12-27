"""从任意工作目录执行与持续集成相同的检查。"""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
skill = root / ".agents/skills/ai-engineering-workflow"
demo = root / "examples/task-filter"
for args in [
    [skill / "tests/test_check.py", "-v"],
    ["-m", "unittest", "discover", "-s", demo, "-v"],
    [skill / "scripts/check.py", demo / "contract.json", demo / "results.json"],
]:
    subprocess.run([sys.executable, "-B", *args], cwd=root, check=True)
