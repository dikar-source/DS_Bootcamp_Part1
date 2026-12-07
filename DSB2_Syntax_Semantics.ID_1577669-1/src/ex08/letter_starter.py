import sys

def name_email(line):
    list_email = [a.strip() for a in line.split('\t')]
    name = list_email[0]
    email = list_email[2]
    return name, email

def main():
    if len(sys.argv) != 2:
        return
    
    input_mail = sys.argv[1]

    with open('employees.tsv', 'r') as fin:
        next(fin)
        for line in fin:
            name, email = name_email(line)
            if email == input_mail:
                print(f"{name}, добро пожаловать в нашу команду! Мы уверены, что работать вместе с тобой будет очень приятно. Для нас это важно - мы стремимся, чтобы в компании работались именно такие люди.")


if __name__ == '__main__':
    main()