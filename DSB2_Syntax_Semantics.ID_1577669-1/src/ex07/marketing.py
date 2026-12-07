import sys

def set_clients():
    clients = ['andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
        'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
        'elon@paypal.com', 'jessica@gmail.com']
    return set(clients)

def set_participants():
    participants = ['walter@heisenberg.com', 'vasily@mail.ru',
        'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
        'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com']
    return set(participants)

def set_recipients():
    recipients = ['andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is']
    return set(recipients)

def call_center():
    return list(set_clients() - set_recipients())

def potential_clients():
    return list(set_participants() - set_clients())

def loyalty_program():
    return list(set_clients() - set_participants())

def main():
    if len(sys.argv) != 2:
        return

    request = sys.argv[1]

    if request == 'call_center':
        print(call_center())
    elif request == 'potential_clients':
        print(potential_clients())
    elif request == 'loyalty_program':
        print(loyalty_program())
    else:
        raise Exception("Unknown request")

if __name__ == '__main__':
    main()