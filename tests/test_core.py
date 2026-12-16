import sympy as sp

from commutatorx import (build_operators, commutes, explain_commutator,
                         hbar, m, psi, x)


def ops(V=None):
    return build_operators(V)


def test_x_p_canonical():
    res, ok = commutes(ops()["x"], ops()["p"])
    assert sp.simplify(res - sp.I * hbar * psi) == 0
    assert not ok


def test_x_and_force_commute():
    assert commutes(ops()["x"], ops()["F"])[1]


def test_x_and_potential_commute():
    assert commutes(ops()["x"], ops()["PE"])[1]


def test_p_with_potential():
    # [p, V] psi = -i hbar V' psi, with V = x**2
    res, ok = commutes(ops()["p"], ops()["PE"])
    assert sp.simplify(res + 2 * sp.I * hbar * x * psi) == 0
    assert not ok


def test_ke_and_constant_potential_commute():
    assert commutes(ops(sp.Integer(5))["KE"], ops(sp.Integer(5))["PE"])[1]


def test_ke_and_x_dependent_potential_do_not_commute():
    assert not commutes(ops()["KE"], ops()["PE"])[1]


def test_hamiltonian_with_x():
    # [H, x] psi = -(hbar**2 / m) psi'
    res, ok = commutes(ops()["H"], ops()["x"])
    expected = -hbar**2 / m * sp.diff(psi, x)
    assert sp.simplify(res - expected) == 0
    assert not ok


def test_antisymmetry():
    a, b = ops()["x"], ops()["p"]
    r1, _ = commutes(a, b)
    r2, _ = commutes(b, a)
    assert sp.simplify(r1 + r2) == 0


def test_derivation_ratio():
    d = explain_commutator(ops()["x"], ops()["p"])
    assert sp.simplify(d.ratio - sp.I * hbar) == 0
    assert not d.commutes
    assert "DO NOT commute" in d.text()
    assert "align*" in d.latex()
