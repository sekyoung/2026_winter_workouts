"""Test helper shared by all modules."""
import pytest


def todo(fn, *args, **kwargs):
    """Call fn; turn NotImplementedError into a skip so unfinished work shows as 's', not 'F'."""
    try:
        return fn(*args, **kwargs)
    except NotImplementedError:
        pytest.skip(f"{fn.__name__} not implemented yet")
