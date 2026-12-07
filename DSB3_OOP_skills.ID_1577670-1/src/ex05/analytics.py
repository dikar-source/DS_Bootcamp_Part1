import os
from random import randint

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
        def __init__(self, data):
            self.data = data

        def counts(self):
            eagle = 0
            for i in self.data:
                eagle += i[0]
            tails = len(self.data) - eagle
            return eagle, tails

        def fractions(self, eagle, tails):
            total = eagle + tails
            return eagle / total, tails / total

    class Analytics(Calculations):
        def predict_random(self, cnt):
            result = []
            for i in range(cnt):
                if randint(0, 1) == 1:
                    result.append([0, 1])
                else:
                    result.append([1, 0])
            return result

        def predict_last(self):
            return self.data[-1]

        def save_file(self, data, file_name, extension='txt'):
            with open(f"{file_name}.{extension}", 'w') as fout:
                fout.write(data)