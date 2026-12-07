def parse_csv_line(line):
    fields = []
    current = ""
    in_quotes = False

    for ch in line:
        if ch == '"':
            in_quotes = not in_quotes
            current += ch
        elif ch == ',' and not in_quotes:
            fields.append(current)
            current = ""
        else:
            current += ch
    
    fields.append(current)
    return fields

def convert_csv_to_tsv(line):
    line = line.rstrip('\n')
    fields = parse_csv_line(line)
    return '\t'.join(fields)

def convert_file(input_file, output_file):
    with open(input_file, 'r') as fin:
        with open(output_file, 'w') as fout:
            for line in fin:
                fout.write(convert_csv_to_tsv(line) + '\n')

def read_and_write():
    convert_file('ds.csv', 'ds.tsv')

if __name__ == '__main__':
    read_and_write()
