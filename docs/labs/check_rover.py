# Campus Rover regression checks · MIT License (see ../LICENSE-CODE.txt)
from pathlib import Path
import subprocess
import sys


def main():
    compiled = Path(__file__).with_name("rover.pyc")
    if not compiled.is_file():
        print("Build rover.pyc successfully before running these checks.")
        return 1

    # Route text, expected completed legs, expected charge in percent.
    cases = [
        ("50 20 3 5 4 1", 3, 40),
        ("30 20 1 10", 1, 20),
        ("40 20 3 5 30 1", 1, 35),
    ]
    passed = True
    for route, legs, charge in cases:
        expected = [f"Legs completed {legs}", f"Final charge {charge}%"]
        run = subprocess.run(
            [sys.executable, str(compiled)], input=route + "\n",
            text=True, capture_output=True,
        )
        observed = run.stdout.splitlines()
        if run.returncode == 0 and observed == expected:
            print("PASS", route)
        else:
            passed = False
            print("FAIL", route)
            print("  Expected", expected)
            print("  Observed", observed, "exit", run.returncode)
            if run.stderr:
                print(run.stderr.strip())
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
