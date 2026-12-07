import sys
import os

class Research:
    def __init__(self, file_path):
        self.file_path = file_path
        self._validate_file()

    def _validate_file(self):
        if not os.path.exists(self.file_path):
            raise Exception("Файл не найден")

        with open(self.file_path, 'r') as fin:
            lines = fin.read().splitlines()
        
        if len(lines) < 2:
            raise Exception("Данных не достаточно, меньше 2 строк")

        header = lines[0].split(',')
        
        if len(header) != 2:
            raise Exception("В заголовке не два значения")

        for line in lines[1:]:
            values = [v.strip() for v in line.split(',')]

            if len(values) != 2:
                raise Exception("Значений в строках не по два")

            if values[0] not in "01" or values[1] not in "01":
                raise Exception("Значения не корректные")

            if values[0] == values[1]:
                raise Exception("Значения в строке равны")

    def file_reader(self, has_header=True):
        with open(self.file_path, 'r') as fin:
            result = []
            if has_header:
                next(fin)
            for i in fin:
                result.append([int(num.strip()) for num in i.split(',')])
            return result

    class Calculations:
        def counts(self, data):
            eagle = 0
            tails = 0
            for i in data:
                eagle += i[0]
            tails = len(data) - eagle
            return eagle, tails

        def fractions(self, eagle, tails):
            total = eagle + tails
            percent_eagle = eagle / total
            percent_tails = tails / total
            return percent_eagle, percent_tails

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise Exception("Количество входных данных не равняется 2")
    research = Research(sys.argv[1])
    data = research.file_reader()
    print(data)

    eagle, tails = research.Calculations().counts(data)
    print(eagle, tails)

    percent_eagle, percent_tails = research.Calculations().fractions(eagle, tails)
    print(f"{percent_eagle:.4f} {percent_tails:.4f}")