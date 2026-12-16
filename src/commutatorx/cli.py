"""Command line interface: ``commutatorx x p``."""

from __future__ import annotations

import argparse
import sys

import sympy as sp

from .explain.derivation import explain_commutator
from .library.position import build_operators, x


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="commutatorx",
        description="Compute a commutator [A, B] with a step-by-step derivation.",
    )
    parser.add_argument("A", nargs="?", help="first operator, e.g. x")
    parser.add_argument("B", nargs="?", help="second operator, e.g. p")
    parser.add_argument("--potential", default="x**2",
                        help="potential V(x) as an expression (default: x**2)")
    parser.add_argument("--latex", action="store_true",
                        help="print LaTeX instead of plain text")
    parser.add_argument("--list", action="store_true",
                        help="list available operators")
    args = parser.parse_args(argv)

    V = sp.sympify(args.potential, locals={"x": x})
    ops = build_operators(V)

    if args.list or not (args.A and args.B):
        print("Available operators:", ", ".join(ops))
        return 0

    for name in (args.A, args.B):
        if name not in ops:
            print(f"Unknown operator '{name}'. Choose from: {', '.join(ops)}",
                  file=sys.stderr)
            return 2

    d = explain_commutator(ops[args.A], ops[args.B])
    print(d.latex() if args.latex else d.text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
