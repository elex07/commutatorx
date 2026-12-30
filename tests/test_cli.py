import io
from contextlib import redirect_stderr, redirect_stdout

import sympy as sp

from commutatorx import __version__, x
from commutatorx.cli import main, parse_potential


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        try:
            code = main(argv)
        except SystemExit as exc:  # argparse exits for --version
            code = exc.code
    return code, out.getvalue(), err.getvalue()


def test_x_p_does_not_commute():
    code, out, _ = run(["x", "p"])
    assert code == 0 and "DO NOT commute" in out


def test_x_force_commutes():
    code, out, _ = run(["x", "F"])
    assert code == 0 and "COMMUTE" in out and "DO NOT" not in out


def test_list_operators():
    code, out, _ = run(["--list"])
    assert code == 0
    for name in ["x", "p", "KE", "PE", "H", "F"]:
        assert name in out


def test_unknown_operator():
    code, _, err = run(["x", "nope"])
    assert code == 2 and "Unknown operator" in err


def test_custom_potential():
    code, out, _ = run(["H", "x", "--potential", "x**4"])
    assert code == 0 and "[H,x]" in out


def test_bad_potentials_are_rejected_politely():
    for bad in ["__import__('os')", "y**2", "x**", "x;x"]:
        code, _, err = run(["x", "p", "--potential", bad])
        assert code == 2, bad
        assert "error" in err, bad


def test_latex_flag_and_format_option():
    for argv in (["x", "p", "--latex"], ["x", "p", "--format", "latex"]):
        code, out, _ = run(argv)
        assert code == 0 and "align*" in out


def test_version_flag():
    code, out, _ = run(["--version"])
    assert code == 0 and __version__ in out


def test_parse_potential():
    assert parse_potential("x**2") == x**2
    assert parse_potential("x^2") == x**2
    assert parse_potential("5") == 5
    assert sp.simplify(parse_potential("m*x**2") - sp.Symbol("m", positive=True) * x**2) == 0
