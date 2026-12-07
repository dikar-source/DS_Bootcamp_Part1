#!/usr/bin/env python3

import sys
import resource

def read_all(filename):
    with open(filename, 'r') as fin:
        for line in fin:
            yield line

def main():
    if len(sys.argv) != 2:
        raise Exception('Ошибка, неверное количество входных данных')
    
    filename = sys.argv[1]

    start = resource.getrusage(resource.RUSAGE_SELF)

    lines = read_all(filename)

    for line in lines:
        pass

    end = resource.getrusage(resource.RUSAGE_SELF)

    user_time = end.ru_utime - start.ru_utime
    system_time = end.ru_stime - start.ru_stime
    total_time = user_time + system_time

    peak_memory = end.ru_maxrss / (1024 ** 2)

    print(f'Peak Memory Usage = {peak_memory:.3f} GB')
    print(f'User Mode Time + System Mode Time = {total_time:.2f}s')

if __name__ == '__main__':
    main()