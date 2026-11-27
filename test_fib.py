# Импортируем функцию из нашего файла fib.py
from fib import fibonacci_up_to

def test_fibonacci_standard():
    # Проверяем обычный случай: до 10
    # Ожидаемый результат: 0, 1, 1, 2, 3, 5, 8
    expected = [0, 1, 1, 2, 3, 5, 8]
    assert fibonacci_up_to(10) == expected

def test_fibonacci_zero():
    # Проверяем граничный случай: вводим 0
    # Ожидаемый результат: [0]
    assert fibonacci_up_to(0) == [0]

def test_fibonacci_negative():
    # Проверяем отрицательное число: должно вернуть пустой список
    assert fibonacci_up_to(-5) == []

def test_fibonacci_one():
    # Проверяем число 1
    # Ожидаемый результат: [0, 1, 1] (так как 1 <= 1)
    assert fibonacci_up_to(1) == [0, 1, 1]