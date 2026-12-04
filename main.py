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
    return math.exp(math.cos(x))


def print_integration_results(func, params, eps):
    """Виводить результати інтегрування усіма трьома методами"""
    rect = RectangleIntegrator.from_dict(func, params)
    trapez = TrapezoidIntegrator.from_dict(func, params)
    simps = SimpsonIntegrator.from_dict(func, params)
    print()
    for integrator in [rect, trapez, simps]:
        print(integrator)
        print(integrator.adaptive_integrate(eps=eps))
        print()


def main():
    """Точка входу програми."""
    params_control = {"a": 0, "b": 1}
    params_var = {"a": 0, "b": 1}
    print("********** Виконання контрольного прикладу **********")
    print_integration_results(control_function, params_control, 0.0001)
    print()
    print()
    print("********** Виконання індивідуального варіанту №5 **********")
    print_integration_results(target_function, params_var, 0.00002)
    print()
    print()
    print("********** Виконання індивідуального варіанту №5 (підвищена точність) **********")
    print_integration_results(target_function, params_var, 0.000002)


if __name__ == "__main__":
    main()
