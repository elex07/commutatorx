import re

from commutatorx import __version__


def test_version_format():
    assert re.fullmatch(r"\d+\.\d+\.\d+", __version__)
