"""Shared test setup. You don't need to change this file.

- `exercise("day1_basics")` loads a file from the same week folder as the test.
- Code that still raises NotImplementedError shows as skipped, not failed.
"""

import importlib.util
import sys

import pytest


@pytest.fixture
def exercise(request, monkeypatch):
    folder = request.path.parent

    def load(name):
        monkeypatch.syspath_prepend(str(folder))
        unique = f"{folder.name}_{name}".replace("-", "_")
        spec = importlib.util.spec_from_file_location(unique, folder / f"{name}.py")
        module = importlib.util.module_from_spec(spec)
        sys.modules[unique] = module
        spec.loader.exec_module(module)
        return module

    return load


@pytest.hookimpl(wrapper=True)
def pytest_runtest_call(item):
    try:
        return (yield)
    except NotImplementedError:
        pytest.skip("not attempted yet")
