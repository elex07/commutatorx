"""Commutator evaluation on an arbitrary wavefunction."""

import sympy as sp

from ..library.position import psi


def commutes(A, B, f=psi):
    """Return ``([A,B] f, bool)``.

    With the default symbolic ``psi(x)`` the result holds for every
    wavefunction. The boolean is True only if [A, B] f simplifies to zero.
    """
    result = sp.simplify(sp.expand(A.commutator(B)(f).doit()))
    return result, result == 0
