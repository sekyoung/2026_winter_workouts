"""Regenerate exercises.py from solutions.py for every module.

Each function body in solutions.py is replaced by its docstring plus
`raise NotImplementedError`. Classes keep their header, docstring, decorators
and class-level statements; each method inside is stubbed the same way.
Names listed in the module-level list `GIVEN` (functions or classes) are
copied whole: helpers you are not asked to write. Inside a class, a method
whose name is listed as "Class.method" in GIVEN is also copied whole.

Run from afternoon-workbook/:  python tools/make_stubs.py
It refuses to overwrite an exercises.py that differs from a fresh stub
unless you pass --force, so your own work is never lost.
"""
import ast
import sys
from pathlib import Path

HEADER = '"""{doc}\n\nYOUR WORK GOES HERE. Fill in each function, then run:\n    pytest python/{folder}\nUnfinished functions show up as skipped tests.\n"""\n'


def _start(node):
    decos = getattr(node, "decorator_list", [])
    return min([node.lineno] + [d.lineno for d in decos])


def _has_doc(node):
    first = node.body[0]
    return isinstance(first, ast.Expr) and isinstance(getattr(first, "value", None), ast.Constant) and isinstance(first.value.value, str)


STRIP_HINTS = False  # set per module by `STUB_STRIP_HINTS = True` in solutions.py


def _bare_header(node):
    """'def name(args):' with every annotation removed (for modules where writing hints is the exercise)."""
    import copy

    n = copy.deepcopy(node)
    n.returns = None
    a = n.args
    for arg in a.posonlyargs + a.args + a.kwonlyargs + [a.vararg, a.kwarg]:
        if arg is not None:
            arg.annotation = None
    n.decorator_list, n.body = [], [ast.Pass()]
    return " " * node.col_offset + ast.unparse(n).splitlines()[0] + "\n"


def _stub_func(node, lines):
    indent = " " * (node.col_offset + 4)
    if STRIP_HINTS:
        decos = "".join(lines[_start(node) - 1: node.lineno - 1])
        seg = decos + _bare_header(node)
        if _has_doc(node):
            seg += "".join(lines[node.body[0].lineno - 1: node.body[0].end_lineno])
    else:
        keep_to = node.body[0].end_lineno if _has_doc(node) else node.body[0].lineno - 1
        seg = "".join(lines[_start(node) - 1: keep_to])
    return seg + indent + "raise NotImplementedError\n"


def _stub_class(node, lines, given, cls_name):
    body_start = node.body[0].lineno
    out = ["".join(lines[_start(node) - 1: body_start - 1])]
    for i, stmt in enumerate(node.body):
        if i == 0 and _has_doc(node):
            out.append("".join(lines[stmt.lineno - 1: stmt.end_lineno]))
            continue
        full = "".join(lines[_start(stmt) - 1: stmt.end_lineno])
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out.append("\n")
            out.append(full if f"{cls_name}.{stmt.name}" in given else _stub_func(stmt, lines))
        else:
            out.append(full)
    return "".join(out)


def stub_source(src: str, folder: str) -> str:
    global STRIP_HINTS
    tree = ast.parse(src)
    STRIP_HINTS = "STUB_STRIP_HINTS = True" in src
    given = set()
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "GIVEN" for t in node.targets):
            given = set(ast.literal_eval(node.value))
    lines = src.splitlines(keepends=True)
    mod_doc = ast.get_docstring(tree) or ""
    title = mod_doc.split("\n\n")[0].replace(" (reference solutions)", "")
    out = [HEADER.format(doc=title, folder=folder)]
    body = tree.body[1:] if mod_doc else tree.body
    for node in body:
        full = "".join(lines[_start(node) - 1: node.end_lineno])
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            seg = full if node.name in given else _stub_func(node, lines)
        elif isinstance(node, ast.ClassDef):
            seg = full if node.name in given else _stub_class(node, lines, given, node.name)
        else:
            seg = full
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            seg = "\n\n" + seg
        elif out and out[-1].lstrip("\n").startswith(("import", "from")) and not isinstance(node, (ast.Import, ast.ImportFrom)):
            seg = "\n" + seg
        out.append(seg)
    return "".join(out).rstrip() + "\n"


def main():
    force = "--force" in sys.argv
    root = Path(__file__).resolve().parent.parent / "python"
    for sol in sorted(root.glob("*/solutions.py")):
        folder = sol.parent.name
        new = stub_source(sol.read_text(), folder)
        ex = sol.parent / "exercises.py"
        if ex.exists() and ex.read_text() != new and not force:
            print(f"skip {ex} (differs from a fresh stub; use --force to overwrite)")
            continue
        ex.write_text(new)
        print(f"wrote {ex}")


if __name__ == "__main__":
    main()
