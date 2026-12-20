"""Regenerate exercises.py from solutions.py for every module.

Each function body in solutions.py is replaced by its docstring plus
`raise NotImplementedError`, except functions named in the module-level
list `GIVEN`, which are copied whole (helpers you are not asked to write).

Run from afternoon-workbook/:  python tools/make_stubs.py
It refuses to overwrite an exercises.py that differs from a fresh stub
unless you pass --force, so your own work is never lost.
"""
import ast
import sys
from pathlib import Path

HEADER = '"""{doc}\n\nYOUR WORK GOES HERE. Fill in each function, then run:\n    pytest python/{folder}\nUnfinished functions show up as skipped tests.\n"""\n'


def stub_source(src: str, folder: str) -> str:
    tree = ast.parse(src)
    given = set()
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "GIVEN" for t in node.targets):
            given = set(ast.literal_eval(node.value))
    lines = src.splitlines(keepends=True)
    out = []
    mod_doc = ast.get_docstring(tree) or ""
    title = mod_doc.split("\n\n")[0].replace(" (reference solutions)", "")
    out.append(HEADER.format(doc=title, folder=folder))
    body = tree.body[1:] if mod_doc else tree.body
    for node in body:
        seg = "".join(lines[node.lineno - 1 - len(getattr(node, "decorator_list", [])): node.end_lineno])
        if isinstance(node, ast.FunctionDef) and node.name not in given:
            header_end = node.body[0].lineno - 1
            doc_node = node.body[0]
            has_doc = isinstance(doc_node, ast.Expr) and isinstance(getattr(doc_node, "value", None), ast.Constant)
            keep_to = doc_node.end_lineno if has_doc else header_end
            seg = "".join(lines[node.lineno - 1: keep_to])
            indent = " " * (node.col_offset + 4)
            seg += f"{indent}raise NotImplementedError\n"
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            seg = "\n\n" + seg
        elif out and out[-1].lstrip("\n").startswith(("import", "from")) and not isinstance(node, (ast.Import, ast.ImportFrom)):
            seg = "\n" + seg
        out.append(seg)
    text = "".join(out).rstrip() + "\n"
    return text


def main():
    force = "--force" in sys.argv
    root = Path(__file__).resolve().parent.parent / "python"
    for sol in sorted(root.glob("m*/solutions.py")):
        folder = sol.parent.name
        new = stub_source(sol.read_text(), folder)
        ex = sol.parent / "exercises.py"
        if ex.exists() and ex.read_text() != new and not force:
            print(f"skip {ex} (already edited; use --force to overwrite)")
            continue
        ex.write_text(new)
        print(f"wrote {ex}")


if __name__ == "__main__":
    main()
