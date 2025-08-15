# emoticon_converter/test.py
"""
Colored tests for emoticon_converter.py.

Usage (run from inside the `emoticon_converter` folder):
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

PY_FILE = Path(__file__).parent / "emoticon_converter.py"

def print_fail(msg: str):
    print(f"{RED}{BOLD}FAIL{RESET} - {msg}")

def print_pass(msg: str):
    print(f"{GREEN}PASS{RESET} - {msg}")

def ensure_file_exists() -> bool:
    if not PY_FILE.exists():
        print_fail("emoticon_converter.py not found in the current folder.")
        print("  Expected layout:")
        print("    emoticon_converter/")
        print("      README.md")
        print("      emoticon_converter.py")
        print("      test.py")
        return False
    return True

def run_case(inp: str) -> str:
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
    print("Running tests for emoticon_converter.py...\n")

    if not ensure_file_exists():
        sys.exit(1)

    passed = 0
    total = 0

    total += 1; passed += check(
        "Happy face only",
        "hello :)",
        "hello 🙂"
    )
    total += 1; passed += check(
        "Sad face only",
        "goodbye :(",
        "goodbye 🙁"
    )
    total += 1; passed += check(
        "Both happy and sad",
        "Hello :) Goodbye :(",
        "Hello 🙂 Goodbye 🙁"
    )

    print(f"\n{GREEN}Passed: {passed}{RESET}  {RED}Failed: {total - passed}{RESET}  Total: {total}")
    if passed != total:
        sys.exit(1)

if __name__ == "__main__":
    main()
