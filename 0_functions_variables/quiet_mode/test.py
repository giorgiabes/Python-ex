# quiet_mode/test.py
"""
Colored tests for quiet_mode.py.

Usage (run from inside the `quiet_mode` folder):
    python test.py
"""

import subprocess
import sys
from pathlib import Path

# ANSI color codes
GREEN = "\033[92m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

# Path to student's program (expected to be in the same folder)
PY_FILE = Path(__file__).parent / "quiet_mode.py"

def print_fail(msg: str):
    print(f"{RED}{BOLD}FAIL{RESET} - {msg}")

def print_pass(msg: str):
    print(f"{GREEN}PASS{RESET} - {msg}")

def ensure_file_exists() -> bool:
    if not PY_FILE.exists():
        print_fail("quiet_mode.py not found in the current folder.")
        print("  Expected layout:")
        print("    quiet_mode/")
        print("      README.md")
        print("      quiet_mode.py")
        print("      test.py")
        return False
    return True

def run_case(inp: str) -> str:
    """Run quiet_mode.py with the given stdin and return stdout (stripped of trailing newlines)."""
    result = subprocess.run(
        [sys.executable, str(PY_FILE)],
        input=inp,
        text=True,
        capture_output=True,
        cwd=PY_FILE.parent
    )
    out = result.stdout
    if result.returncode != 0 and result.stderr:
        out += f"\n[stderr]\n{result.stderr}"
    return out.rstrip("\n\r")

def check(name: str, inp: str, expected: str) -> bool:
    got = run_case(inp + "\n")
    ok = (got == expected)
    if ok:
        print_pass(name)
    else:
        print_fail(name)
        print(f"  input:    {inp!r}")
        print(f"  expected: {expected!r}")
        print(f"  got:      {got!r}")
    return ok

def main():
    print("Running tests for quiet_mode.py...\n")

    if not ensure_file_exists():
        sys.exit(1)

    passed = 0
    total = 0

    total += 1; passed += check("HELLO -> hello", "HELLO", "hello")
    total += 1; passed += check("THIS IS PYTHON -> this is python", "THIS IS PYTHON", "this is python")
    total += 1; passed += check("2025 -> 2025", "2025", "2025")

    print(f"\n{GREEN}Passed: {passed}{RESET}  {RED}Failed: {total - passed}{RESET}  Total: {total}")
    if passed != total:
        sys.exit(1)

if __name__ == "__main__":
    main()
