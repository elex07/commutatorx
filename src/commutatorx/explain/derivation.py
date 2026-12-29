"""Step-by-step derivations of commutators."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional

import sympy as sp

from ..library.position import psi


@dataclass
class Step:
    """One line of a derivation."""

    note: str
    label: str
    expr: sp.Basic


def _fmt(prefix: str, expr, indent: str = "   ") -> str:
    """Put short expressions on the same line, multi-line ones below."""
    s = sp.pretty(expr, use_unicode=True)
    if "\n" not in s:
        return f"{indent}{prefix} {s}"
    block = "\n".join(indent + "   " + line for line in s.splitlines())
    return f"{indent}{prefix}\n{block}"


@dataclass
class Derivation:
    """A commutator worked out step by step."""

    title: str
    steps: List[Step] = field(default_factory=list)
    result: Optional[sp.Basic] = None
    ratio: Optional[sp.Basic] = None  # set when result == ratio * psi
    commutes: bool = False

    def add(self, note: str, label: str, expr) -> None:
        self.steps.append(Step(note, label, expr))

    def text(self) -> str:
        out = [f"{self.title} acting on psi(x)\n"]
        for i, s in enumerate(self.steps, 1):
            out.append(f"{i}. {s.note}\n" + _fmt(f"{s.label} =", s.expr))
        verdict = "COMMUTE" if self.commutes else "DO NOT commute"
        shown = self.ratio if self.ratio is not None else self.result
        out.append("\n" + _fmt(f"Result: {self.title} =", shown, indent=""))
        out.append(f"-> {verdict}")
        return "\n".join(out)

    def latex(self) -> str:
        rows = []
        for s in self.steps:
            rows.append(
                rf"{s.label} &= {sp.latex(s.expr)} \quad & \text{{{s.note}}}"
            )
        return "\\begin{align*}\n" + " \\\\\n".join(rows) + "\n\\end{align*}"

    def __str__(self) -> str:
        return self.text()


def _evaluate(expr):
    """Evaluate pending derivatives; report whether anything changed."""
    evaluated = expr.doit()
    return evaluated, evaluated != expr


def explain_commutator(A, B, f=psi) -> Derivation:
    """Derive ``[A, B] f`` one step at a time."""
    d = Derivation(f"[{A.name},{B.name}]")
    ab = f"{A.name}{B.name}psi"
    ba = f"{B.name}{A.name}psi"

    Bf = B(f)
    d.add(f"Apply {B.name} to psi", f"{B.name}psi", Bf)
    ABf = A(Bf)
    d.add(f"Apply {A.name} to that", ab, ABf)
    Af = A(f)
    d.add(f"Apply {A.name} to psi", f"{A.name}psi", Af)
    BAf = B(Af)
    d.add(f"Apply {B.name} to that", ba, BAf)

    ABf, changed = _evaluate(ABf)
    if changed:
        d.add("Evaluate the derivatives (product rule)", ab, ABf)
    BAf, changed = _evaluate(BAf)
    if changed:
        d.add("Evaluate the derivatives (product rule)", ba, BAf)

    label = f"[{A.name},{B.name}]psi"
    raw = ABf - BAf
    d.add("Subtract", label, raw)

    final = sp.simplify(sp.expand(raw))
    d.add("Expand and cancel", label, final)

    d.result = final
    d.commutes = final == 0
    ratio = sp.simplify(final / f)
    if not ratio.has(f) and not ratio.has(sp.Derivative):
        d.ratio = ratio
    return d
