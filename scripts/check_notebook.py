"""Static structure/syntax check; no data or third-party packages required."""
import ast
import json
from pathlib import Path
import re

NOTEBOOK = Path(__file__).resolve().parents[1] / "GWS_Bug_River_Reproduction.ipynb"
nb = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
assert nb["nbformat"] == 4 and nb["nbformat_minor"] >= 5
ids = []
figures = []
headings = []
code_count = 0
for i, cell in enumerate(nb["cells"]):
    assert isinstance(cell["source"], (str, list))
    ids.append(cell["id"])
    s = "".join(cell["source"])
    if cell["cell_type"] == "markdown":
        headings.extend(int(n) for n in re.findall(r"^## Figure (\d+)\.", s, re.M))
        continue
    assert cell["cell_type"] == "code", i
    assert cell["execution_count"] is None and cell["outputs"] == [], i
    code_count += 1
    tree = ast.parse(s, filename=f"cell_{i}")
    compile(tree, f"cell_{i}", "exec")
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
            continue
        if node.func.id == "save_figure" and len(node.args) >= 2:
            stem = node.args[1]
            if isinstance(stem, ast.Constant) and isinstance(stem.value, str):
                figures.append(int(re.match(r"figure_(\d+)_", stem.value).group(1)))
assert len(ids) == len(set(ids)) and all(re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", x) for x in ids)
assert headings == list(range(3, 11)), headings
assert figures == list(range(3, 11)), figures
print(f"OK: {len(nb['cells'])} cells ({code_count} code), all code compiles; figure headings and save calls 3–10.")
