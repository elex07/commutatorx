"""Command line interface: ``commutatorx x p``."""

from __future__ import annotations

import argparse
import re
import sys

import sympy as sp

from . import __version__
from .explain.derivation import explain_commutator
from .library.position import build_operators, hbar, m, x

_ALLOWED = re.compile(r"^[A-Za-z0-9\s+\-*/^().,]+$")


def parse_potential(text: str):
    """Read a potential V(x) from text, with friendly errors.

    Only letters, digits and ``+ - * / ^ ( ) . ,`` are accepted, and the result
    may depend only on ``x`` (and ``m``, ``hbar``).
    """
    if not _ALLOWED.match(text):
        raise ValueError(
            "the potential may only use letters, digits and + - * / ^ ( ) . ,"
        )
    try:
        V = sp.sympify(text, locals={"x": x, "m": m, "hbar": hbar})
    except Exception as exc:  # SymPy raises several different error types
        raise ValueError(f"could not read the potential {text!r}") from exc
    extra = V.free_symbols - {x, m, hbar}
    if extra:
        names = ", ".join(sorted(str(s) for s in extra))
        raise ValueError(f"the potential may only depend on x, not on: {names}")
    return V


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="commutatorx",
        description="Compute a commutator [A, B] with a step-by-step derivation.",
    )
    parser.add_argument("A", nargs="?", help="first operator, e.g. x")
    parser.add_argument("B", nargs="?", help="second operator, e.g. p")
    parser.add_argument("--potential", default="x**2",
                        help="potential V(x) as an expression (default: x**2)")
    parser.add_argument("--format", choices=["text", "latex"], default="text",
                        help="output format (default: text)")
    parser.add_argument("--latex", action="store_true",
                        help="shortcut for --format latex")
    parser.add_argument("--list", action="store_true",
                        help="list available operators")
    parser.add_argument("--version", action="version",
                        version=f"commutatorx {__version__}")
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)

    try:
        V = parse_potential(args.potential)
    except ValueError as exc:
        print(f"commutatorx: error: {exc}", file=sys.stderr)
        return 2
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
    fmt = "latex" if args.latex else args.format
    print(d.latex() if fmt == "latex" else d.text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
