class WithIndex:
    """
    Ітератор-еквівалент вбудованої функції enumerate.
    Повертає кортежі (індекс, елемент).
    """
    def __init__(self, iterable, start=0):
        if not hasattr(iterable, "__iter__"):
            raise TypeError("'iterable' має бути ітерованим об'єктом")
        self._iterable = iter(iterable)
        self._index = start

    def __iter__(self):
        return self

    def __next__(self):
        try:
            item = next(self._iterable)
        except StopIteration:
            raise StopIteration
        result = (self._index, item)
        self._index += 1
        return result


# --- Приклади ---
print("Використання з початковим індексом за замовчуванням (0):")
for index, fruit in WithIndex(['apple', 'banana', 'cherry']):
    print(f"Індекс: {index}, Фрукт: {fruit}")

print("\n" + "="*30 + "\n")

print("Використання з іншим початковим індексом (10):")
for index, number in WithIndex(('one', 'two', 'three'), start=10):
    print(f"Індекс: {index}, Слово: {number}")