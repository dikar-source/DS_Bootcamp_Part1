#!/usr/bin/env python3

import timeit
import random
from collections import Counter

def random_list():
    return [random.randint(0, 100) for i in range(1_000_000)]

def dict_get(data):
    result = {}
    for num in data:
        result[num] = result.get(num, 0) + 1
    return result

def dict_get_top(get_dict):
    return sorted(get_dict.items(), key=lambda x: x[1], reverse=True)[:10]

def dict_counter(data):
    count = Counter(data)
    return count

def dict_counter_top(count):
    return count.most_common(10)

def main():
    data = random_list()

    time_get = timeit.timeit(lambda: dict_get(data), number=1)
    time_count = timeit.timeit(lambda: dict_counter(data), number=1)

    get_dict = dict_get(data)
    count = dict_counter(data)

    time_get_top = timeit.timeit(lambda: dict_get_top(get_dict), number=1)
    time_count_top = timeit.timeit(lambda: dict_counter_top(count), number=1)

    print(f'my function: {time_get:.7f}')
    print(f'Counter: {time_count:.7f}')
    print(f'my top: {time_get_top:.7f}')
    print(f"Counter's top: {time_count_top:.7f}")

if __name__ == '__main__':
    main()