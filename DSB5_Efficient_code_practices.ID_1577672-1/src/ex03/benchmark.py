#!/usr/bin/env python3

import sys
import timeit
from functools import reduce

def sum_squares_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i * i
    return total

def sum_squares_reduce(n):
    return reduce(lambda total, i: total + i * i, range(1, n + 1), 0)

def main():
    if len(sys.argv) != 4:
        raise Exception('Неверное количество входных данных')

    function_name = sys.argv[1]
    number = int(sys.argv[2])
    n = int(sys.argv[3])

    functions = {
        'loop': sum_squares_loop,
        'reduce': sum_squares_reduce
    }

    if function_name not in functions:
        raise Exception('Функция не найдена')

    time = timeit.timeit(lambda: functions[function_name](n), number=number)

    print(time)

if __name__ == '__main__':
    main()