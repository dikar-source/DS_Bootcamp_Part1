import os
import logging
import json
import requests
from random import randint
from config import TELEGRAM_TOKEN, TELEGRAM_CHAT_ID, FILENAME

logging.basicConfig(
    filename=FILENAME,
    level=logging.INFO,
    format='%(asctime)s %(message)s',
)

class Research:
    def __init__(self, file_path):
        logging.info(f"Инициализация Research с файлом: {file_path}")
        self.file_path = file_path
        self._validate_file()

    def _validate_file(self):
        logging.info(f"Проверка файла: {self.file_path}")
        if not os.path.exists(self.file_path):
            logging.error(f"Файл {self.file_path} не найден")
            raise Exception("Файл не найден")

        with open(self.file_path, 'r') as fin:
            lines = fin.read().splitlines()
        
        if len(lines) < 2:
            logging.error(f"Файл {self.file_path} состоит из менее 2 строк")
            raise Exception("Данных не достаточно, меньше 2 строк")

        header = lines[0].split(',')
        
        if len(header) != 2:
            logging.error(f"Заголовок файла {self.file_path} состоит не из 2 значений")
            raise Exception("В заголовке не два значения")

        for line in lines[1:]:
            values = [v.strip() for v in line.split(',')]

            if len(values) != 2:
                logging.error("Значений в строках не по два")
                raise Exception("Значений в строках не по два")

            if values[0] not in "01" or values[1] not in "01":
                logging.error("Значения не корректные")
                raise Exception("Значения не корректные")

            if values[0] == values[1]:
                logging.error("Значения в строке равны")
                raise Exception("Значения в строке равны")

    def file_reader(self, has_header=True):
        logging.info(f"Чтение файла: {self.file_path}, has_header={has_header}")
        with open(self.file_path, 'r') as fin:
            result = []
            if has_header:
                next(fin)
            for i in fin:
                result.append([int(num.strip()) for num in i.split(',')])
            logging.info(f"Прочитано {len(result)} строк")
            return result

    class Calculations:
        def __init__(self, data):
            logging.info("Инициализация Calculations")
            self.data = data

        def counts(self):
            logging.info("Подсчёт количества орлов и решек")
            eagle = 0
            for i in self.data:
                eagle += i[0]
            tails = len(self.data) - eagle
            logging.info(f"Количество орлов {eagle}, решек {tails}")
            return eagle, tails

        def fractions(self, eagle, tails):
            logging.info("Подсчёт вероятностей выпадения орла и решки")
            total = eagle + tails
            logging.info(f"Вероятность выпадения орлов: {eagle / total:.4f}, решек: {tails / total:.4f}")
            return eagle / total, tails / total

    class Analytics(Calculations):
        def predict_random(self, cnt):
            logging.info(f"Генерация подбрасываний монеты {cnt} раз")
            result = []
            for i in range(cnt):
                if randint(0, 1) == 1:
                    result.append([1, 0])
                else:
                    result.append([0, 1])
            logging.info(f"Результаты подбрасывания монеты: {result}")
            return result

        def predict_last(self):
            logging.info("Получение результата последнего подбрасывания монеты")
            logging.info(f"Результат последнего подбрасывания: {self.data[-1]}")
            return self.data[-1]

        def save_file(self, data, file_name, extension='txt'):
            logging.info(f"Сохранение результатов в {file_name}.{extension}")
            try:
                with open(f"{file_name}.{extension}", 'w') as fout:
                    fout.write(data)
                logging.info(f"Файл {file_name}.{extension} сохранён")
            except Exception as e:
                logging.error(f"Ошибка, файл {file_name}.{extension} не был сохранён")
                raise

    def send_telegram_message(self, success):
        logging.info("Отправка сообщения в Telegram")
        if success:
            message = "The report has been successfully created"
        else:
            message = "The report hasn't been created due to an error."
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        try:
            response = requests.post(url, json={"chat_id": TELEGRAM_CHAT_ID, "text": message})
            if response.status_code == 200:
                logging.info("Сообщение успешно отправлено")
            else:
                logging.error(f"Ошибка отправления {response.text}")
        except Exception as e:
            logging.error(f"Ошибка отправления {e}")