import sys

def name_surname(email):
    name = email.split('.')[0]
    surname = email.split('.')[1].split('@')[0]
    return name.capitalize(), surname.capitalize()

def main():
    if len(sys.argv) != 2:
        return
    
    input_file = sys.argv[1]

    with open(input_file, 'r') as fin:
        emails = [line.strip() for line in fin]

    with open('employees.tsv', 'w') as fout:
        fout.write('Name\tSurname\tEmail\n')
        for email in emails:
            name, surname = name_surname(email)
            fout.write(f"{name}\t{surname}\t{email}\n")

if __name__ == '__main__':
    main()