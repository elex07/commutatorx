import sympy as sp

from commutatorx import Operator, build_operators, hbar, m, psi, x


def ops():
    return build_operators()


def zero(expr):
    return sp.simplify(sp.expand(expr.doit())) == 0


def test_composition_order():
    o = ops()
    # (x p) psi = x (p psi)
    assert zero((o["x"] * o["p"])(psi) + sp.I * hbar * x * sp.diff(psi, x))


def test_scalar_multiplication_both_sides():
    o = ops()
    assert zero((3 * o["x"])(psi) - 3 * x * psi)
    assert zero((o["x"] * 3)(psi) - 3 * x * psi)


def test_add_sub_neg():
    o = ops()
    assert zero((o["x"] + o["x"])(psi) - 2 * x * psi)
    assert zero((o["x"] - o["x"])(psi))
    assert zero((-o["x"])(psi) + x * psi)


def test_named_and_repr():
    o = ops()
    renamed = o["x"].named("position")
    assert renamed.name == "position"
    assert "position" in repr(renamed)
    assert zero(renamed(psi) - x * psi)


def test_commutator_is_an_operator_named_with_brackets():
    c = ops()["x"].commutator(ops()["p"])
    assert isinstance(c, Operator)
    assert c.name == "[x,p]"


def test_anticommutator_x_p():
    o = ops()
    res = o["x"].anticommutator(o["p"])(psi)
    expected = -sp.I * hbar * (2 * x * sp.diff(psi, x) + psi)
    assert zero(res - expected)


def test_jacobi_identity():
    o = ops()
    A, B, C = o["x"], o["p"], o["PE"]
    total = (A.commutator(B.commutator(C))
             + B.commutator(C.commutator(A))
             + C.commutator(A.commutator(B)))
    assert zero(total(psi))


def test_kinetic_energy_is_p_squared_over_2m():
    o = ops()
    expected = -hbar**2 / (2 * m) * sp.diff(psi, x, 2)
    assert zero(o["KE"](psi) - expected)
