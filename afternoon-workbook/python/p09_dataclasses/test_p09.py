import dataclasses

import pytest


F16 = dict(name="F-16", mass=9295.4, wing_area=27.87)


def test_params(ex):
    p = ex.AircraftParams(**F16)
    assert p.cl_alpha == 5.7
    assert p.wing_loading() == pytest.approx(9295.4 / 27.87)
    assert repr(p).startswith("AircraftParams(name='F-16'")
    assert p == ex.AircraftParams(**F16)
    with pytest.raises(dataclasses.FrozenInstanceError):
        p.mass = 1
    assert len({p, ex.AircraftParams(**F16)}) == 1
    with pytest.raises(ValueError):
        ex.AircraftParams("x", -1, 1)


def test_field_order(ex):
    names = [f.name for f in dataclasses.fields(ex.AircraftParams)]
    assert names == ["name", "mass", "wing_area", "cl_alpha"]


def test_config(ex):
    a, b = ex.SimConfig(), ex.SimConfig()
    a.outputs.append("alpha")
    assert b.outputs == []  # default_factory gives each instance its own list
    assert ex.SimConfig(dt=0.1, t_end=2.0).n_steps() == 20
    c = ex.SimConfig.from_dict({"dt": 0.05, "method": "euler"})
    assert c.method is ex.Method.EULER and c.dt == 0.05
    assert ex.SimConfig.from_dict(c.to_dict()) == c
    assert c.to_dict()["method"] == "euler"


def test_replace(ex):
    p = ex.AircraftParams(**F16)
    q = ex.heavier(p, 1.1)
    assert q.mass == pytest.approx(F16["mass"] * 1.1) and p.mass == F16["mass"]
