#!/usr/bin/env python3

import os

def virtual_space_search():
    return os.environ.get('VIRTUAL_ENV')

def main():
    virt_space = virtual_space_search()
    if virt_space:
        print(f'Your current virtual env is {virt_space}')
    else:
        print(f'No active virtual environment')

if __name__ == '__main__':
    main()