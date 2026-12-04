"""Модуль реалізації класів чисельного інтегрування."""


class BaseIntegrator:
    """Базовий клас для чисельного обчислення визначених інтегралів."""

    order = 1
    method_name = "Базовий метод"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        self.validate_bounds(a, b)
        self.func = func
        self.a = a
        self.b = b

    @classmethod
    def from_dict(cls, func, params):
        """Альтернативний конструктор для створення інтегратора зі словника."""
        a, b = params['a'], params['b']
        return cls(func, a, b)

    @staticmethod
    def validate_bounds(a, b):
        """Перевіряє коректність меж інтегрування."""
        if a >= b:
            raise ValueError("Некоректні межі інтегрування")
        return True

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів."""
        raise NotImplementedError

    def adaptive_integrate(self, eps=1e-4, initial_n=2):
        """Знаходить інтеграл із заданою точністю eps за правилом Рунге."""
        n = initial_n
        i_h = self.integrate(n)
        i_h2 = self.integrate(2 * n)
        while abs(i_h2 - i_h) >= eps * (2 ** self.order - 1):
            n *= 2
            i_h = i_h2
            i_h2 = self.integrate(2 * n)
        err = (i_h2 - i_h) / (2 ** self.order - 1)
        return f"Уточнений результат: {i_h2 + err}(n_min = {2 * n}, похибка = {abs(err)})"

    def __str__(self):
        """Повертає рядкове представлення об'єкта інтегратора."""
        return f"{self.method_name}, [{self.a}, {self.b}], {self.order}"


class RectangleIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою середніх прямокутників."""

    order = 2
    method_name = "Формула прямокутників"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування від батьківського класу."""
        super().__init__(func, a, b)

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів за формулою середніх прямокутників."""
        h = (self.b - self.a) / n
        total = 0
        for i in range(n):
            total += self.func(self.a + i * h + h / 2)
        return h * total


class TrapezoidIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою трапецій."""

    order = 2
    method_name = "Формула трапецій"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування від батьківського класу."""
        super().__init__(func, a, b)

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів за формулою трапецій."""
        h = (self.b - self.a) / n
        total = 0
        for i in range(1, n):
            total += self.func(self.a + i * h)
        return h * ((self.func(self.a) + self.func(self.b)) / 2 + total)


class SimpsonIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою Сімпсона."""

    order = 4
    method_name = "Формула Сімпсона"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування від батьківського класу."""
        super().__init__(func, a, b)

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів за формулою Сімпсона."""
        if n % 2 != 0:
            raise ValueError("Кількість розбиттів n для формули Сімпсона має бути парною")
        h = (self.b - self.a) / n
        total_odd = 0
        total_even = 0
        for i in range(1, n):
            if i % 2 != 0:
                total_odd += self.func(self.a + i * h)
            else:
                total_even += self.func(self.a + i * h)
        return h / 3 * (self.func(self.a) + self.func(self.b) + 4 * total_odd + 2 * total_even)
