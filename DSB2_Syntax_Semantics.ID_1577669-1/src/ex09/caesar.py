import sys

def main():
    if len(sys.argv) != 4:
        raise Exception("Error!")

    command = sys.argv[1]
    text = sys.argv[2]

    try:
        step = int(sys.argv[3])
    except ValueError:
        raise Exception("Error!")

    for ch in text:
        if "а" <= ch <= "я" or "А" <= ch <= "Я" or ch in "ёЁ":
            raise Exception("The script does not support your language yet.")

    if command == "encode":
        step = step
    elif command == "decode":
        step = -step
    else:
        raise Exception("Error!")

    # text_list = [ch for ch in text]
    result = ""
    for ch in text:
        if "a" <= ch <= "z":
            result += chr((ord(ch) - ord("a") + step) % 26 + ord("a"))
        elif "A" <= ch <= "Z":
            result += chr((ord(ch) - ord("A") + step) % 26 + ord("A"))
        else:
            result += ch

    print(result)

if __name__ == '__main__':
    main()