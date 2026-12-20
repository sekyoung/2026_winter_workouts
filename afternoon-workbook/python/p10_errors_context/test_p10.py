import math
import time

import pytest


def test_divergence(ex):
    assert ex.iterate_map(lambda x: x / 2, 8.0, 3) == [8.0, 4.0, 2.0, 1.0]
    with pytest.raises(ex.DivergenceError) as e:
        ex.iterate_map(lambda x: 10 * x, 1.0, 20)
    assert e.value.step == 7 and "step 7" in str(e.value)
    assert isinstance(e.value, ex.SimulationError)


def test_safe_ratio(ex):
    assert ex.safe_ratio(1, 4) == 0.25
    assert math.isnan(ex.safe_ratio(1, 0))
    assert ex.safe_ratio(1, 0, default=0) == 0
    with pytest.raises(TypeError):
        ex.safe_ratio("a", 2)


def test_parse(ex):
    assert ex.parse_float_list("1, 2.5 ,3") == [1.0, 2.5, 3.0]
    with pytest.raises(ValueError, match="'x'.*'y'"):
        ex.parse_float_list("1, x, 2, y")


def test_timer(ex):
    with ex.Timer() as t:
        time.sleep(0.02)
    assert 0.015 < t.elapsed < 0.5
    with pytest.raises(KeyError):
        with ex.Timer() as t2:
            raise KeyError("boom")
    assert t2.elapsed is not None


def test_temporary_attr(ex):
    class Cfg:
        dt = 0.1

    c = Cfg()
    with ex.temporary_attr(c, "dt", 0.5):
        assert c.dt == 0.5
    assert c.dt == 0.1
    with pytest.raises(RuntimeError):
        with ex.temporary_attr(c, "dt", 9):
            raise RuntimeError
    assert c.dt == 0.1
