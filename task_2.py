class InRange:
    """
    Ітератор-аналог вбудованої функції range().
    Генерує послідовність чисел від start до end (end не включається).
    """
    def __init__(self, start, end=None, step=1):
        # Перевірка на цілі числа (імітація поведінки range)
        for arg in (start, end, step):
            if arg is not None and not isinstance(arg, int):
                raise TypeError("Аргументи range мають бути цілими числами")

        # Обробка випадку, коли передано тільки один аргумент
        if end is None:
            self._start = 0
            self._end = start
        else:
            self._start = start
            self._end = end

        if step == 0:
            raise ValueError("Крок не може дорівнювати 0")
        self._step = step

        self._current = self._start

    def __iter__(self):
        return self

    def __next__(self):
        if (self._step > 0 and self._current >= self._end) or \
           (self._step < 0 and self._current <= self._end):
            raise StopIteration

        value = self._current
        self._current += self._step
        return value


# --- Приклади ---
print("Приклад 1: InRange(5) =>", list(InRange(5)))
print("Приклад 2: InRange(2, 8) =>", list(InRange(2, 8)))
print("Приклад 3: InRange(10, 20, 2) =>", list(InRange(10, 20, 2)))
print("Приклад 4: InRange(5, 0, -1) =>", list(InRange(5, 0, -1)))