import typing

import pytest


def hints(f):
    return typing.get_type_hints(f)


def test_mean(ex):
    assert ex.mean([1.0, 2.0, 3.0]) == 2.0
    with pytest.raises(ValueError):
        ex.mean([])
    assert set(hints(ex.mean)) == {"xs", "return"}


def test_first(ex):
    assert ex.first("abc") == "a" and ex.first([]) is None
    assert "return" in hints(ex.first)


def test_apply_all(ex):
    assert ex.apply_all([abs, lambda x: x * 2], -3.0) == [3.0, -6.0]
    assert set(hints(ex.apply_all)) == {"fs", "x", "return"}


def test_stack(ex):
    s = ex.Stack[int]()
    s.push(1)
    s.push(2)
    assert len(s) == 2 and s.peek() == 2 and s.pop() == 2 and s.pop() == 1
    with pytest.raises(IndexError):
        s.pop()
    for m in ("push", "pop", "peek", "__len__"):
        assert "return" in hints(getattr(ex.Stack, m)), f"annotate Stack.{m}"


def test_load_points(ex):
    pts = ex.load_points([{"t": "0.1", "alpha": "0.05", "q": "0"}])
    assert pts == [{"t": 0.1, "alpha": 0.05, "q": 0.0}]
    assert "return" in hints(ex.load_points)
