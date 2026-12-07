def get_list_of_tuples():
    list_of_tuples = [
        ('Russia', '25'),
        ('France', '132'),
        ('Germany', '132'),
        ('Spain', '178'),
        ('Italy', '162'),
        ('Portugal', '17'),
        ('Finland', '3'),
        ('Hungary', '2'),
        ('The Netherlands', '28'),
        ('The USA', '610'),
        ('The United Kingdom', '95'),
        ('China', '83'),
        ('Iran', '76'),
        ('Turkey', '65'),
        ('Belgium', '34'),
        ('Canada', '28'),
        ('Switzerland', '26'),
        ('Brazil', '25'),
        ('Austria', '14'),
        ('Israel', '12')
    ]
    return list_of_tuples


def main():
    country_dict = {}
    for country in get_list_of_tuples():
        country_dict[country[0]] = int(country[1])
    
    sorted_country = sorted(country_dict.items(), key = lambda x: (-x[1], x[0]))
    
    for country, number in sorted_country:
        print(country)

if __name__ == '__main__':
    main()