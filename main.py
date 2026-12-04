"""Головний модуль запуску чисельного інтегрування."""

import math

from integrators import (
    RectangleIntegrator,
    SimpsonIntegrator,
    TrapezoidIntegrator,
)


def control_function(x):
    """Підінтегральна функція контрольного прикладу."""
    if abs(x) <= 1e-8:
        return -0.5
    return (math.cos(x) - 1) / (x ** 2)


def target_function(x):
    """Підінтегральна функція згідно з індивідуальним варіантом."""
    pass


def main():
    """Точка входу програми."""
    print("********** Виконання контрольного прикладу **********")
    rect = RectangleIntegrator(control_function, 0, 1)
    trapez = TrapezoidIntegrator(control_function, 0, 1)
    simps = SimpsonIntegrator(control_function, 0, 1)
    print()
    for integrator in [rect, trapez, simps]:
        print(integrator)
        print(integrator.adaptive_integrate(eps=0.0001))
        print()


if __name__ == "__main__":
    main()
