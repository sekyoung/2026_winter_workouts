"""One-step integrators (from P08)."""


def _axpy(a, x, y):
    return [a * xi + yi for xi, yi in zip(x, y)]


class Euler:
    order = 1

    def step(self, f, t, x, dt):
        return _axpy(dt, f(t, x), x)


class RK4:
    order = 4

    def step(self, f, t, x, dt):
        k1 = f(t, x)
        k2 = f(t + dt / 2, _axpy(dt / 2, k1, x))
        k3 = f(t + dt / 2, _axpy(dt / 2, k2, x))
        k4 = f(t + dt, _axpy(dt, k3, x))
        return [xi + dt / 6 * (a + 2 * b + 2 * c + d) for xi, a, b, c, d in zip(x, k1, k2, k3, k4)]


def make_integrator(name):
    table = {"euler": Euler, "rk4": RK4}
    if name not in table:
        raise ValueError(f"unknown integrator {name!r}; choose from {sorted(table)}")
    return table[name]()
