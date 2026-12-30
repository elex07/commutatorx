"""Run the examples in the README, docs and notebook so they cannot go stale."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY_BLOCK = re.compile(r"```python\n(.*?)```", re.S)


def _run_markdown(path: Path) -> int:
    namespace: dict = {}
    blocks = PY_BLOCK.findall(path.read_text(encoding="utf-8"))
    for block in blocks:
        exec(compile(block, str(path), "exec"), namespace)
    return len(blocks)


def test_readme_examples_run():
    readme = ROOT / "README.md"
    if readme.exists():
        assert _run_markdown(readme) >= 2


def test_docs_examples_run():
    docs = ROOT / "docs"
    if docs.exists():
        total = sum(_run_markdown(p) for p in sorted(docs.glob("*.md")))
        assert total >= 4


def test_notebook_cells_run():
    path = ROOT / "examples" / "quickstart.ipynb"
    if not path.exists():
        return
    nb = json.loads(path.read_text(encoding="utf-8"))
    namespace: dict = {}
    for cell in nb["cells"]:
        if cell["cell_type"] == "code":
            exec(compile("".join(cell["source"]), str(path), "exec"), namespace)
