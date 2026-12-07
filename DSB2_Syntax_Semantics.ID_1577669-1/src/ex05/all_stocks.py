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

def process_expression(mean, companies, stocks, reverse):
    mean_cap = mean.capitalize()
    mean_upp = mean.upper()

    if mean_cap in companies:
        ticker = companies[mean_cap]
        price = stocks[ticker]
        print(f"{mean} stock price is {price}")
    elif mean_upp in stocks:
        company = reverse[mean_upp]
        print(f"{mean} is a ticker symbol for {company}")
    else:
        print(f"{mean} is an unknown company or an unknown ticker symbol")    

#'Apple': 'AAPL': 287.73,
def main():
    flag = True

    if len(sys.argv) != 2:
        flag = False

    if flag:
        parts = [p.strip() for p in sys.argv[1].split(',')]
        if any(part == '' for part in parts):
            flag = False

    companies = get_companies()
    stocks = get_stocks()
    reverse = get_reverse_companies(companies)

    if flag:
        for mean in parts:
            process_expression(mean, companies, stocks, reverse) 

if __name__ == '__main__':
    main()