import sys

def read_numbers(filename):
    numbers = []
    with open(filename) as f:
        for line in f:
            number = int(line)
            numbers.append(number)
    
    return numbers

def calculate_moves(numbers, target):
    # тут вычисляем кол-во шагов для каждого элемента, основываясь на медианном числе.
    # abs(num - target) - это грубо говоря расстояние от середины до рассматриваемого числа,
    # медиана обеспечивает нименьшее расстояние
    total_moves = 0
    for num in numbers:
        total_moves += abs(num - target)
    
    return total_moves

def find_min_moves(numbers):
    sorted_numbers = sorted(numbers)
    # выбираем число из середины, если нечетное кол-во, и одно из двух если четное
    n = len(sorted_numbers)
    if n % 2 == 1:
        median = sorted_numbers[n // 2]
    else:
        median = sorted_numbers[n // 2]
    
    min_moves = calculate_moves(numbers, median)
    
    return min_moves

def main():
    filename = sys.argv[1]
    numbers = read_numbers(filename)
    min_moves = find_min_moves(numbers)
    
    if min_moves <= 20:
        print(min_moves)
    else:
        print("20 ходов недостаточно для приведения всех элементов массива к одному числу")

if __name__ == "__main__":
    main()