"""Checks your package in p11_packaging/mine/ (src layout). WB_SOLUTIONS=1 checks solution/ instead."""
import importlib
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent
ROOT = HERE / ("solution" if os.environ.get("WB_SOLUTIONS") else "mine")


@pytest.fixture(scope="module")
def wbsim():
    if not (ROOT / "src" / "wbsim" / "__init__.py").exists():
        pytest.skip(f"create {ROOT}/src/wbsim/ first (see README)")
    sys.path.insert(0, str(ROOT / "src"))
    for name in [m for m in sys.modules if m == "wbsim" or m.startswith("wbsim.")]:
        del sys.modules[name]
    try:
        yield importlib.import_module("wbsim")
    finally:
        sys.path.remove(str(ROOT / "src"))


def test_pyproject():
    if not ROOT.exists():
        pytest.skip("no package yet")
    text = (ROOT / "pyproject.toml").read_text()
    assert 'name = "wbsim"' in text
    assert "[project.scripts]" in text and "wbsim.cli:main" in text


def test_public_api(wbsim):
    for name in ["Euler", "RK4", "make_integrator", "Lorenz", "Pendulum"]:
        assert hasattr(wbsim, name), f"wbsim should export {name} from __init__.py"
    assert wbsim.__version__


def test_modules(wbsim):
    from wbsim import integrators, systems  # noqa: F401
    assert wbsim.make_integrator("rk4").order == 4


def test_cli(wbsim, capsys):
    from wbsim.cli import main
    assert main(["--system", "pendulum", "--method", "rk4", "--dt", "0.01", "--t-end", "0"]) == 0
    assert capsys.readouterr().out.split() == ["1.000000", "0.000000"]
    main(["--system", "lorenz", "--t-end", "0.01", "--dt", "0.01"])
    assert len(capsys.readouterr().out.split()) == 3
