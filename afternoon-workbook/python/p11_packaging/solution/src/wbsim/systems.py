"""Dynamical systems (from P07)."""
import math


class Pendulum:
    name = "pendulum"

    def __init__(self, L=1.0, g=9.81, c=0.0):
        self.L, self.g, self.c = L, g, c

    def rhs(self, t, x):
        th, om = x
        return [om, -(self.g / self.L) * math.sin(th) - self.c * om]


class Lorenz:
    name = "lorenz"

    def __init__(self, sigma=10.0, rho=28.0, beta=8.0 / 3.0):
        self.sigma, self.rho, self.beta = sigma, rho, beta

    def rhs(self, t, x):
        a, b, c = x
        return [self.sigma * (b - a), a * (self.rho - c) - b, a * b - self.beta * c]


SYSTEMS = {"pendulum": (Pendulum, [1.0, 0.0]), "lorenz": (Lorenz, [1.0, 1.0, 1.0])}
