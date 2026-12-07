import sys
from random import randint

class Research:
    def __init__(self, file_path):
        self.file_path = file_path
        self._validate_file()

    def _validate_file(self):
        try:
            with open(self.file_path, 'r') as fin:
                lines = fin.read().splitlines()
        except FileNotFoundError:
            raise Exception("Файл не найден")
        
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

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise Exception("Количество входных данных не равняется 2")
    research = Research(sys.argv[1])
    data = research.file_reader()
    print(data)

    analysis = Research.Analytics(data)

    eagle, tails = analysis.counts()
    print(eagle, tails)

    percent_eagle, percent_tails = analysis.fractions(eagle, tails)
    print(f"{percent_eagle:.4f} {percent_tails:.4f}")

    random_predictions = analysis.predict_random(3)
    print(random_predictions)

    last_prediction = analysis.predict_last()
    print(last_prediction)