class Must_Read:
    def read_and_print(self):
        with open('data.csv', 'r') as fin:
            print(fin.read(), end="")

if __name__ == "__main__":
    Must_Read().read_and_print()