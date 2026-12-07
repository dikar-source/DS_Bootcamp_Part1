import os
import subprocess

def search_env():
    if os.environ.get('VIRTUAL_ENV') is None:
        raise Exception("Мы находимся вне окружения")

def save():
    result = subprocess.run(['pip', 'freeze'], capture_output=True, text=True)
    with open('requirements.txt', 'w') as f:
        f.write(result.stdout)

def main():
    search_env()
    subprocess.run(['pip', 'install', 'beautifulsoup4', 'pytest'])
    save()

if __name__ == '__main__':
    main()