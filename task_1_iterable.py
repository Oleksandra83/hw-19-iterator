def with_index(iterable, start=0):
    """
    Аналог вбудованої функції enumerate.
    Повертає генератор кортежів (індекс, елемент).
    """
    if not hasattr(iterable, "__iter__"):
        raise TypeError("'iterable' має бути ітерованим об'єктом")

    index = start
    for item in iterable:
        yield index, item
        index += 1


# --- Приклади використання ---
print("Використання з початковим індексом за замовчуванням (0):")
for i, fruit in with_index(['apple', 'banana', 'cherry']):
    print(i, fruit)

print("\nВикористання з іншим початковим індексом (10):")
for i, word in with_index(('one', 'two', 'three'), start=10):
    print(i, word)