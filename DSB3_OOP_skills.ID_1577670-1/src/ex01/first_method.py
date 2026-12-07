class Research:
    def file_reader(self):
        with open('data.csv', 'r') as fin:
            return fin.read()

if __name__ == "__main__":
    file = Research().file_reader()
    print(file, end="")