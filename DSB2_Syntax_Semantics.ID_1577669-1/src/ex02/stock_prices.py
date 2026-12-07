import sys

def get_companies():
    return {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }

def get_stocks():
    return {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }

def main():
    if len(sys.argv) == 2:
        company = sys.argv[1].capitalize()
        companies = get_companies()
        stocks = get_stocks()
        if company in companies:
            print(stocks[companies[company]])
        else:
            print("Unknown company")

if __name__ == '__main__':
    main()