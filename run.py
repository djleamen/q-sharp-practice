"""Run an exercise on the local Q# simulator: python run.py 1   (or 2, or 3)"""
import sys
from pathlib import Path

from qdk import qsharp

ROOT = Path(__file__).parent


def main(number: str) -> None:
    exercise = next(ROOT.glob(f"{number}/*.qs"), None) if number.isdigit() else None
    if exercise is None:
        sys.exit(__doc__)
    qsharp.eval(exercise.read_text(encoding="utf-8"))
    print("Result:", qsharp.eval("Main()"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
