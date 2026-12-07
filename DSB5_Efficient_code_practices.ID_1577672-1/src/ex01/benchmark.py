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

def find_gmail_map(emails):
    result = map(lambda email: email if email.endswith('@gmail.com') else None, emails)
    return list(result)

def main():
    emails = get_emails()
    time_comp = timeit.timeit(lambda: list_comprehensions(emails), number=90_000_000)
    time_app = timeit.timeit(lambda: list_append(emails), number=90_000_000)
    time_map = timeit.timeit(lambda: find_gmail_map(emails), number=90_000_000)

    list_time = sorted([time_comp, time_app, time_map])    

    if time_comp == list_time[0]:
        print('It is better to use a list comprehension')
        print(f'{list_time[0]} vs {list_time[1]} vs {list_time[2]}')
    elif time_app == list_time[0]:
        print('It is better to use a loop')
        print(f'{list_time[0]} vs {list_time[1]} vs {list_time[2]}')
    else:
        print('It is better to use a map')
        print(f'{list_time[0]} vs {list_time[1]} vs {list_time[2]}')

if __name__ == '__main__':
    main()