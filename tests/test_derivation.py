import sympy as sp

from commutatorx import build_operators, explain_commutator, hbar, psi, x


def ops():
    return build_operators()


def test_step_order_for_x_p():
    d = explain_commutator(ops()["x"], ops()["p"])
    notes = [s.note for s in d.steps[:4]]
    assert notes == ["Apply p to psi", "Apply x to that",
                     "Apply x to psi", "Apply p to that"]


def test_product_rule_step_is_shown_for_x_p():
    d = explain_commutator(ops()["x"], ops()["p"])
    steps = [s for s in d.steps if "product rule" in s.note]
    assert len(steps) == 1
    assert steps[0].label == "pxpsi"
    expected = -sp.I * hbar * (psi + x * sp.diff(psi, x))
    assert sp.simplify(sp.expand(steps[0].expr - expected)) == 0
    assert "product rule" in d.text()


def test_no_product_rule_step_when_nothing_to_evaluate():
    d = explain_commutator(ops()["x"], ops()["F"])
    assert not any("product rule" in s.note for s in d.steps)


def test_last_step_matches_result():
    d = explain_commutator(ops()["x"], ops()["p"])
    assert d.steps[-1].expr == d.result
    assert d.steps[-1].note == "Expand and cancel"


def test_commuting_pair_verdict():
    d = explain_commutator(ops()["x"], ops()["PE"])
    assert d.commutes
    text = d.text()
    assert "COMMUTE" in text and "DO NOT" not in text


def test_non_commuting_pair_verdict_and_ratio():
    d = explain_commutator(ops()["x"], ops()["p"])
    assert not d.commutes
    assert sp.simplify(d.ratio - sp.I * hbar) == 0
    assert "DO NOT commute" in d.text()


def test_ratio_is_none_for_differential_result():
    d = explain_commutator(ops()["H"], ops()["x"])
    assert d.ratio is None
    assert not d.commutes


def test_latex_and_str():
    d = explain_commutator(ops()["x"], ops()["p"])
    assert d.latex().startswith("\\begin{align*}")
    assert d.latex().rstrip().endswith("\\end{align*}")
    assert str(d) == d.text()
