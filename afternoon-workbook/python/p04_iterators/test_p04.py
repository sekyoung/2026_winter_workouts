import itertools

from wbtools import todo


def test_countdown_class(ex):
    assert list(todo(lambda: list(ex.Countdown(3)))) == [3, 2, 1]


def test_countdown_gen(ex):
    assert todo(lambda: list(ex.countdown(4))) == [4, 3, 2, 1]


def test_euler_trajectory(ex):
    gen = todo(ex.euler_trajectory, lambda x: -x, 1.0, 0.1)
    pts = todo(lambda: list(itertools.islice(gen, 3)))
    assert [round(t, 10) for t, _ in pts] == [0.0, 0.1, 0.2]
    assert abs(pts[2][1] - 0.81) < 1e-12


def test_take_until(ex):
    gen = ex.euler_trajectory(lambda x: -x, 1.0, 0.1)
    pts = todo(ex.take_until, gen, lambda p: p[1] < 0.5)
    assert pts[-1][1] < 0.5 <= pts[-2][1]


def test_windows(ex):
    assert todo(lambda: list(ex.windows([1, 2, 3, 4], 2))) == [(1, 2), (2, 3), (3, 4)]
    assert list(ex.windows([1], 2)) == []
    big = ex.windows(itertools.count(), 3)  # works on infinite input: it is lazy
    assert next(big) == (0, 1, 2)


def test_parse_log(ex):
    lines = ["# header", "k=1 loss=0.5", "", "k=2 loss=0.25  "]
    assert todo(lambda: list(ex.parse_log(lines))) == [(1, 0.5), (2, 0.25)]


def test_grid(ex):
    assert todo(ex.grid_points, [0, 1], "ab") == [(0, "a"), (0, "b"), (1, "a"), (1, "b")]
