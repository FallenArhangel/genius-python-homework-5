import utilities

number1 = input('Введите числа через пробел: ')
numbers = list(map(int, number1.split()))

print(numbers)

utilities.calculate_average(numbers)
utilities.find_max(numbers)