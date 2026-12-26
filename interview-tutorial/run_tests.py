"""Run every solution's checks: python3 run_tests.py"""
import pathlib
import subprocess
import sys

folder = pathlib.Path(__file__).parent / "solutions"
failed = []
files = sorted(f for f in folder.glob("*.py") if f.name != "helpers.py")
for f in files:
    if subprocess.run([sys.executable, str(f)], capture_output=True).returncode:
        failed.append(f.name)
print(f"{len(files) - len(failed)} of {len(files)} passed")
if failed:
    sys.exit("Failed: " + ", ".join(failed))
