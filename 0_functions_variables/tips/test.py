# tips/test.py
"""
Colored tests for tips.py (prompt-tolerant, substring match).

Usage (run from inside the `tips` folder):
    python test.py
"""

import subprocess
import sys
import re
from pathlib import Path

# ANSI color codes
GREEN = "\033[92m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

PY_FILE = Path(__file__).parent / "tips.py"


def print_fail(msg: str):
    print(f"{RED}{BOLD}FAIL{RESET} - {msg}")


def print_pass(msg: str):
    print(f"{GREEN}PASS{RESET} - {msg}")


def ensure_file_exists() -> bool:
    if not PY_FILE.exists():
        print_fail("tips.py not found in the current folder.")
        print("  Expected layout:")
        print("    tips/")
        print("      README.md")
        print("      tips.py")
        print("      test.py")
        return False
    return True


def strip_ansi(s: str) -> str:
    return re.sub(r"\x1B\[[0-?]*[ -/]*[@-~]", "", s)


def run_case(inputs: list[str]) -> str:
    """
    Run the student program, feed inputs, and return full stdout (prompts included).
    We'll search inside this text for the expected 'Leave $X.XX'.
    """
    result = subprocess.run(
        [sys.executable, str(PY_FILE)],
        input="\n".join(inputs) + "\n",
        text=True,
        capture_output=True,
        cwd=PY_FILE.parent,
    )
    return strip_ansi(result.stdout)


def check(name: str, inputs: list[str], expected: str) -> bool:
    out = run_case(inputs)
    ok = expected in out  # substring match tolerates prompts on same line
    if ok:
        print_pass(name)
    else:
        print_fail(name)
        print(f"  inputs:   {inputs!r}")
        print(f"  expected substring: {expected!r}")
        print(f"  got:      {out!r}")
    return ok


def main():
    print("Running tests for tips.py...\n")

    if not ensure_file_exists():
        sys.exit(1)

    passed = 0
    total = 0

    total += 1
    passed += check("Meal $50.00, Tip 15%", ["$50.00", "15%"], "Leave $7.50")
    total += 1
    passed += check("Meal $100.00, Tip 18%", ["$100.00", "18%"], "Leave $18.00")
    total += 1
    passed += check("Meal $15.00, Tip 25%", ["$15.00", "25%"], "Leave $3.75")

    print(
        f"\n{GREEN}Passed: {passed}{RESET}  {RED}Failed: {total - passed}{RESET}  Total: {total}"
    )
    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
