"""Position-space operators for a particle in one dimension."""

from __future__ import annotations

from typing import Dict, Optional

import sympy as sp

from ..core.operator import Operator

x = sp.symbols("x", real=True)
hbar, m = sp.symbols("hbar m", positive=True)
psi = sp.Function("psi")(x)


def build_operators(V: Optional[sp.Basic] = None) -> Dict[str, Operator]:
    """Return a dict of named operators for the potential ``V(x)``.

    The default potential is ``x**2``. Pass any SymPy expression in ``x``.

    Derivatives of the wavefunction are kept unevaluated (``Derivative``) until
    a derivation asks for them, so the product rule can be shown as a step.
    """
    if V is None:
        V = x**2

    X = Operator(lambda f: x * f, "x")
    P = Operator(lambda f: -sp.I * hbar * sp.Derivative(f, x), "p")
    KE = ((1 / (2 * m)) * (P * P)).named("KE")
    PE = Operator(lambda f: V * f, "PE")
    H = (KE + PE).named("H")
    F = Operator(lambda f: -sp.diff(V, x) * f, "F")

    return {"x": X, "p": P, "KE": KE, "PE": PE, "H": H, "F": F}
