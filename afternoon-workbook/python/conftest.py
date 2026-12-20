"""Shared pytest fixture: loads the module under test.

By default the tests run against your `exercises.py` in the same folder.
Set WB_SOLUTIONS=1 to run them against `solutions.py` instead
(useful to check that a test itself is right before you blame your code).
"""
import importlib.util
import os

import pytest


@pytest.fixture(scope="module")
def ex(request):
    folder = request.path.parent
    name = "solutions" if os.environ.get("WB_SOLUTIONS") else "exercises"
    path = folder / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"{folder.name}_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module



@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Report a test that hits an unimplemented exercise (NotImplementedError) as skipped, not failed."""
    outcome = yield
    report = outcome.get_result()
    if call.when == "call" and call.excinfo is not None and call.excinfo.errisinstance(NotImplementedError):
        report.outcome = "skipped"
        report.longrepr = (str(item.path), item.location[1] or 0, "Skipped: exercise not implemented yet")
