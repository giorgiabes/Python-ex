# mass_to_energy/test.py
"""
Colored tests for mass_to_energy.py.

Usage (run from inside the `mass_to_energy` folder):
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

PY_FILE = Path(__file__).parent / "mass_to_energy.py"


def print_fail(msg: str):
    print(f"{RED}{BOLD}FAIL{RESET} - {msg}")


def print_pass(msg: str):
    print(f"{GREEN}PASS{RESET} - {msg}")


def ensure_file_exists() -> bool:
    if not PY_FILE.exists():
        print_fail("mass_to_energy.py not found in the current folder.")
        print("  Expected layout:")
        print("    mass_to_energy/")
        print("      README.md")
        print("      mass_to_energy.py")
        print("      test.py")
        return False
    return True


def run_case(inp: str) -> str:
    """Run the student program and return ONLY the final integer printed (ignores prompts/labels)."""
    result = subprocess.run(
        [sys.executable, str(PY_FILE)],
        input=inp,
        text=True,
        capture_output=True,
        cwd=PY_FILE.parent,
    )
    out = result.stdout.strip()

    # Grab the last integer from stdout (so 'm: 1' or 'E: 900...' is fine)
    numbers = re.findall(r"\d+", out)
    return numbers[-1] if numbers else out


def check(name: str, inp: str, expected: str) -> bool:
    got = run_case(inp + "\n")
    ok = got == expected
    if ok:
        print_pass(name)
    else:
        print_fail(name)
        print(f"  input:    {inp!r}")
        print(f"  expected: {expected!r}")
        print(f"  got:      {got!r}")
    return ok


def main():
    print("Running tests for mass_to_energy.py...\n")

    if not ensure_file_exists():
        sys.exit(1)

    passed = 0
    total = 0
    c = 300000000

    total += 1
    passed += check("Mass 1", "1", str(1 * c**2))
    total += 1
    passed += check("Mass 14", "14", str(14 * c**2))
    total += 1
    passed += check("Mass 50", "50", str(50 * c**2))

    print(
        f"\n{GREEN}Passed: {passed}{RESET}  {RED}Failed: {total - passed}{RESET}  Total: {total}"
    )
    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
