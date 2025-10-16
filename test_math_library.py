import pytest
from math_library import fibonacci, bubble_sort, sieve_of_eratosthenes

#Тесты для функции fibonacci
class TestFibonacci:

    def test_fibonacci_positive(self):
        #Тест с корректными положительными входными данными
        assert fibonacci(0) == []
        assert fibonacci(1) == [0]
        assert fibonacci(2) == [0, 1]
        assert fibonacci(5) == [0, 1, 1, 2, 3]
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_fibonacci_invalid_type(self):
        #Тест с неверным типом данных
        with pytest.raises(TypeError):
            fibonacci("5")
        with pytest.raises(TypeError):
            fibonacci(5.5)
        with pytest.raises(TypeError):
            fibonacci([5])

class TestBubbleSort:
    #Тесты для функции bubble_sort

    def test_bubble_sort_normal(self):
        #Тест обычной сортировки
        assert bubble_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]
        assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
        assert bubble_sort([1]) == [1]
        assert bubble_sort([]) == []

    def test_bubble_sort_invalid_input(self):
        #Тест с неверными входными данными
        with pytest.raises(TypeError):
            bubble_sort("not a list")
        with pytest.raises(TypeError):
            bubble_sort(123)
        with pytest.raises(TypeError):
            bubble_sort([1, 2, "not a number"])

class TestSieveOfEratosthenes:
    #Тесты для функции sieve_of_eratosthenes

    def test_sieve_normal(self):
        #Тест с корректными входными данными
        assert sieve_of_eratosthenes(2) == [2]
        assert sieve_of_eratosthenes(10) == [2, 3, 5, 7]
        assert sieve_of_eratosthenes(20) == [2, 3, 5, 7, 11, 13, 17, 19]
        assert sieve_of_eratosthenes(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    def test_sieve_invalid_input(self):
        #Тест с неверными входными данными
        with pytest.raises(ValueError):
            sieve_of_eratosthenes(1)
        with pytest.raises(ValueError):
            sieve_of_eratosthenes(0)
        with pytest.raises(ValueError):
            sieve_of_eratosthenes(-5)
        with pytest.raises(TypeError):
            sieve_of_eratosthenes("10")
        with pytest.raises(TypeError):
            sieve_of_eratosthenes(10.5)


# Запуск тестов
if __name__ == "__main__":
    pytest.main([__file__, "-v"])