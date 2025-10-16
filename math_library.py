#Генерация n чисел последовательности Фибоначчи
def fibonacci(n):

    if not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 0:
        raise ValueError("n должно быть неотрицательным числом")
    if n == 0:
        return []
    elif n == 1:
        return [0]

    fib_sequence = [0, 1]
    for i in range(2, n):
        fib_sequence.append(fib_sequence[i - 1] + fib_sequence[i - 2])

    return fib_sequence[:n]

#Сортировка списка чисел методом пузырька
def bubble_sort(numbers):

    if not isinstance(numbers, list):
        raise TypeError("Входные данные должны быть списком")

    # Проверяем, что все элементы - числа
    for num in numbers:
        if not isinstance(num, (int, float)):
            raise TypeError("Все элементы списка должны быть числами")

    sorted_numbers = numbers.copy()
    n = len(sorted_numbers)

    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_numbers[j] > sorted_numbers[j + 1]:
                sorted_numbers[j], sorted_numbers[j + 1] = sorted_numbers[j + 1], sorted_numbers[j]

    return sorted_numbers

#Нахождение всех простых чисел до n с помощью решета Эратосфена
def sieve_of_eratosthenes(n):

    if not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 2:
        raise ValueError("n должно быть не менее 2")

    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False

    primes = [i for i in range(2, n + 1) if is_prime[i]]
    return primes


if __name__ == "__main__":
    # Демонстрация работы функций
    print("Fibonacci(10):", fibonacci(10))
    print("Bubble sort:", bubble_sort([64, 34, 25, 12, 22, 11, 90]))
    print("Primes up to 30:", sieve_of_eratosthenes(30))