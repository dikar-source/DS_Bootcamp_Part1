#!/usr/bin/env python3

import timeit

def get_emails():
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 
        'anna@live.com', 'philipp@gmail.com']
    return emails * 5

def list_comprehensions(emails):
    result = [email for email in emails if email.endswith('@gmail.com')]
    return result

def list_append(emails):
    result = []
    for email in emails:
        if email.endswith('@gmail.com'):
            result.append(email)
    return result

def main():
    emails = get_emails()
    time_comp = timeit.timeit(lambda: list_comprehensions(emails), number=90_000_000)
    time_app = timeit.timeit(lambda: list_append(emails), number=90_000_000)

    if time_comp <= time_app:
        print('It is better to use a list comprehension')
        print(f'{time_comp} vs {time_app}')
    else:
        print('It is better to use a loop')
        print(f'{time_app} vs {time_comp}')

if __name__ == '__main__':
    main()