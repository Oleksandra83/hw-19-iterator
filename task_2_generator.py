def in_range(start, end=None, step=1):
    """
    Генератор-аналог вбудованої функції range().
    Повертає послідовність чисел від start до end (end не включається).
    """
    # Перевірка типів
    for arg in (start, end, step):
        if arg is not None and not isinstance(arg, int):
            raise TypeError("Аргументи range мають бути цілими числами")

    # Якщо переданий тільки один аргумент
    if end is None:
        end = start
        start = 0

    if step == 0:
        raise ValueError("Крок не може дорівнювати 0")

    # Логіка генерації чисел
    if step > 0:
        while start < end:
            yield start
            start += step
    else:
        while start > end:
            yield start
            start += step


# --- Приклади ---
print("Приклад 1: in_range(5) =>", list(in_range(5)))
print("Приклад 2: in_range(2, 8) =>", list(in_range(2, 8)))
print("Приклад 3: in_range(10, 20, 2) =>", list(in_range(10, 20, 2)))
print("Приклад 4: in_range(5, 0, -1) =>", list(in_range(5, 0, -1)))