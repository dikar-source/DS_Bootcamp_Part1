import sys
import os

class Research:
    def __init__(self, file_path):
        self.file_path = file_path
        self._validate_file()

    def _validate_file(self):
        if not os.path.exists(self.file_path):
            raise Exception("Error!") # проверяю наличие файла

        with open(self.file_path, 'r') as fin:
            lines = fin.read().splitlines()
        
        if len(lines) < 2:
            raise Exception("Error!") # проверяю количество строк

        header = lines[0].split(',')
        
        if len(header) != 2:
            raise Exception("Error!") # проверяю количество столбцов в заголовке

        for line in lines[1:]:
            values = [v.strip() for v in line.split(',')]

            if len(values) != 2:
                raise Exception("Error!") # проверяю сколько значений в строке

            if values[0] not in "01" or values[1] not in "01":
                raise Exception("Error!") # проверяю состоят ли значения из 0 и 1

            if values[0] == values[1]:
                raise Exception("Error!") # проверяю на индивидуальность значений

    def file_reader(self):
        with open(self.file_path, 'r') as fin:
            return fin.read()

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise Exception("Error!") # проверяю количество входных данных
    research = Research(sys.argv[1])
    print(research.file_reader(), end="")
