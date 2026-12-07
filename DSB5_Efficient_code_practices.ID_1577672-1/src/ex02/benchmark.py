#!/usr/bin/env python3

import sys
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

def find_gmail_map(emails):
    result = map(lambda email: email if email.endswith('@gmail.com') else '', emails)
    return list(result)

def list_filter(emails):
    return list(filter(lambda email: email.endswith('@gmail.com'), emails))

def main():
    if len(sys.argv) != 3:
        raise Exception('Неверное количество входных данных')

    function_name = sys.argv[1]
    count = int(sys.argv[2])

    emails = get_emails()

    functions = {
        'loop': list_append,
        'list_comprehension': list_comprehensions,
        'map': find_gmail_map,
        'filter': list_filter,
    }

    if function_name not in functions:
        raise Exception('Функция не найдена')

    time = timeit.timeit(lambda: functions[function_name](emails), number=count)

    print(time)
    
if __name__ == '__main__':
    main()