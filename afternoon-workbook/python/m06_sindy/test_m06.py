import numpy as np
from scipy.integrate import solve_ivp
from wbtools import todo

dt = 0.002
t = np.arange(0, 10, dt)
lorenz = lambda t, x: [10 * (x[1] - x[0]), x[0] * (28 - x[2]) - x[1], x[0] * x[1] - 8 / 3 * x[2]]
X = solve_ivp(lorenz, (t[0], t[-1]), [-8, 8, 27], t_eval=t, rtol=1e-10, atol=1e-10).y.T
dX_true = np.array([lorenz(0, x) for x in X])

# True coefficients in the degree-2 library order 1,x,y,z,x^2,xy,xz,y^2,yz,z^2
XI_TRUE = np.zeros((10, 3))
XI_TRUE[1, 0], XI_TRUE[2, 0] = -10, 10
XI_TRUE[1, 1], XI_TRUE[2, 1], XI_TRUE[6, 1] = 28, -1, -1
XI_TRUE[3, 2], XI_TRUE[5, 2] = -8 / 3, 1


def test_library(ex):
    Th, labels = todo(ex.poly_library, np.array([[2.0, 3.0]]), 2, ["x", "y"])
    assert labels == ["1", "x", "y", "x^2", "x y", "y^2"]
    assert np.allclose(Th, [[1, 2, 3, 4, 6, 9]])


def test_central_diff(ex):
    tt = np.linspace(0, 1, 101)
    D = todo(ex.central_diff, np.sin(tt)[:, None], tt[1] - tt[0])
    assert np.max(np.abs(D[:, 0] - np.cos(tt))) < 1e-3


def test_stlsq_exact_derivatives(ex):
    Th, _ = todo(ex.poly_library, X, 2)
    Xi = todo(ex.stlsq, Th, dX_true, 0.5)
    assert np.allclose(Xi, XI_TRUE, atol=1e-6)


def test_sindy_pipeline(ex):
    Xi, labels = todo(ex.sindy_fit, X, dt, 2, 0.5, ["x", "y", "z"])
    assert np.array_equal(Xi != 0, XI_TRUE != 0)
    assert np.allclose(Xi, XI_TRUE, atol=0.05)
    lines = todo(ex.equations, Xi, labels, ["x", "y", "z"])
    assert lines[0].startswith("x' = ") and "y" in lines[0]
