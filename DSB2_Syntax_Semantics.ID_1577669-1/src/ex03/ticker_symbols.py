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

def get_reverse_companies(companies):
    reverse = {}
    for comp, tick in companies.items():
        reverse[tick] = comp
    return reverse

def main():
    tick = sys.argv[1].upper()
    companies = get_companies()
    stocks = get_stocks()
    reverse = get_reverse_companies(companies)
    if len(sys.argv) == 2:
        if tick in reverse:
            print(reverse[tick], stocks[tick])
        else:
            print("Unknown ticker")

if __name__ == "__main__":
    main()