class Countdown:
    """
    Ітерабельний клас з підтримкою доступу по індексу.
    """

    def __init__(self, start):
        if start < 0:
            raise ValueError("Початкове значення має бути невід'ємним")
        self.start = start

    def __iter__(self):
        """
        Повертає новий об’єкт ітератора щоразу,
        щоб можна було виконувати кілька ітерацій незалежно.
        """
        return CountdownIterator(self.start)

    def __getitem__(self, index):
        """
        Доступ до елементів по індексу.
        Підтримує тільки цілі числа (int).
        """
        if not isinstance(index, int):
            raise TypeError("Індекс має бути цілим числом")

        if index < 0:
            raise IndexError("Від’ємні індекси не підтримуються")

        value = self.start - index
        if value < 0:
            raise IndexError("Індекс поза межами діапазону")

        return value


class CountdownIterator:
    """Ітератор для зворотного відліку."""
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


# --- Приклади ---
print("Цикл for-in:")
for num in Countdown(5):
    print(num, end=" ")  # 5 4 3 2 1 0

print("\n\nДоступ по індексу:")
cd = Countdown(5)
print(cd[0])  # 5
print(cd[3])  # 2
# print(cd[10])  # IndexError