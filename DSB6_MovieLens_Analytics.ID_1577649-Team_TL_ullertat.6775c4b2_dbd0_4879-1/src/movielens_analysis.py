#!/usr/bin/env python3

from collections import Counter
from datetime import datetime
import requests

class Movies:
    def __init__(self, path_to_the_file, limit=1000):
        data = []
        with open(path_to_the_file, 'r', encoding='utf-8') as fin:
            next(fin)
            for i, line in enumerate(fin):
                if i >= limit:
                    break
                list_string = line.strip().split(',')
                movieId = int(list_string[0])
                title = ','.join(list_string[1:-1]).strip('"')

                genres = list_string[-1]

                year = None
                if title[-5:-1].isdigit():
                    year = int(title[-5:-1])

                dict_data = {'movieId': movieId,
                             'title': title,
                             'year': year,
                             'genres': genres}
                
                data.append(dict_data)
            
            self.data = data

    def dist_by_release(self):
        year_list = []
        for element in self.data:
            if element['year'] != None:
                year_list.append(element['year'])
        release_years = Counter(year_list)
        return dict(release_years.most_common())
    
    def dist_by_genres(self):
        genres_list = []
        for element in self.data:
            genres_list.extend(element['genres'].split('|'))
        genres = Counter(genres_list)
        return dict(genres.most_common())
        
    def most_genres(self, n):
        movies_dict = dict()
        for movie in self.data:
            movies_dict[movie['title']] = len(movie['genres'].split('|'))
        sort_movies = sorted(movies_dict.items(), key=lambda x: x[1], reverse=True)
        return dict(sort_movies[:n])

class Ratings:
    def __init__(self, path_to_the_file, limit=1000):
        data =[]
        with open(path_to_the_file, 'r', encoding='utf-8') as fin:
            next(fin)
            for i, line in enumerate(fin):
                if i >= limit:
                    break
                list_line = line.strip().split(',')
                userId = int(list_line[0])
                movieId = int(list_line[1])
                rating = float(list_line[2])
                timestamp = int(list_line[3])
                year = datetime.fromtimestamp(timestamp).year

                dict_data = {'userId': userId,
                             'movieId': movieId,
                             'rating': rating,
                             'timestamp': timestamp,
                             'year': year}
                
                data.append(dict_data)
            
            self.data = data

    class Movies_ratings:    
        def __init__(self, ratings_data, movies_titles):
            self.data = ratings_data
            self.movies_titles = movies_titles

        def dist_by_year(self):
            year_list = []
            for line in self.data:
                year_list.append(line['year'])
            ratings_by_year = Counter(year_list)
            return dict(sorted(ratings_by_year.items()))
        
        def dist_by_rating(self):
            list_rating = []
            for line in self.data:
                list_rating.append(line['rating'])
            ratings_distribution = Counter(list_rating)
            return dict(sorted(ratings_distribution.items()))
        
        def top_by_num_of_ratings(self, n):
            list_film = []
            for tag in self.data:
                list_film.append(tag['movieId'])
            top_film = Counter(list_film)
            top_movies = dict()
            for film, cnt in dict(top_film).items():
                if film in self.movies_titles:
                    top_movies[self.movies_titles[film]] = cnt
            sorted_top_movies = sorted(top_movies.items(), key=lambda x: x[1], reverse=True)
            return dict(sorted_top_movies[:n])

        def top_by_ratings(self, n, metric='average'):
            ratings_movie = dict()
            for line in self.data:
                movie_id = line['movieId']
                if movie_id not in ratings_movie:
                    ratings_movie[movie_id] = []
                ratings_movie[movie_id].append(line['rating'])

            result_dict = dict()
            for key, value in ratings_movie.items():
                if metric == 'average':
                    result = sum(value) / len(value)
                else:
                    sort_value = sorted(value)
                    if len(sort_value) % 2 == 1:
                        result = sort_value[(len(sort_value) // 2)]
                    else:
                        result_a = sort_value[(len(sort_value) // 2 - 1)]
                        result_b = sort_value[(len(sort_value) // 2)]
                        result = (result_a + result_b) / 2
                result = round(result, 2)
                
                if key in self.movies_titles:
                    result_dict[self.movies_titles[key]] = result

            sorted_items = sorted(result_dict.items(), key=lambda x: x[1], reverse=True)
            return dict(sorted_items[:n])
        
        def top_controversial(self, n):
            ratings_movie = dict()
            for line in self.data:
                movie_id = line['movieId']
                if movie_id not in ratings_movie:
                    ratings_movie[movie_id] = []
                ratings_movie[movie_id].append(line['rating'])

            result_dict = dict()
            for key, value in ratings_movie.items():
                square_average = (sum(value) / len(value)) ** 2

                sum_square = 0
                for i in value:
                    sum_square += i ** 2

                result = sum_square/len(value) - square_average
                result = round(result, 2)
                
                if key in self.movies_titles:
                    result_dict[self.movies_titles[key]] = result

            sorted_items = sorted(result_dict.items(), key=lambda x: x[1], reverse=True)
            return dict(sorted_items[:n])

    class Users:
        def __init__(self, ratings_data, movies_titles):
            self.data = ratings_data
            self.movies_titles = movies_titles
    
        def dist_by_num_of_ratings(self):
            list_cnt_hum = []
            for line in self.data:
                list_cnt_hum.append(line['userId'])
            count = Counter(list_cnt_hum)
            return dict(count.most_common())
    
        def dist_by_avg_rating(self, metric='average'):
            ratings_hum = dict()
            for line in self.data:
                userId = line['userId']
                if userId not in ratings_hum:
                    ratings_hum[userId] = []
                ratings_hum[userId].append(line['rating'])

            result_dict = dict()
            for key, value in ratings_hum.items():
                if metric == 'average':
                    result = sum(value) / len(value)
                else:
                    sort_value = sorted(value)
                    if len(sort_value) % 2 == 1:
                        result = sort_value[(len(sort_value) // 2)]
                    else:
                        result_a = sort_value[(len(sort_value) // 2 - 1)]
                        result_b = sort_value[(len(sort_value) // 2)]
                        result = (result_a + result_b) / 2
                result = round(result, 2)

                result_dict[key] = result

            sorted_items = sorted(result_dict.items(), key=lambda x: x[1], reverse=True)
            return dict(sorted_items)
        
        def top_controversial(self, n):
            ratings_movie = dict()
            for line in self.data:
                userId = line['userId']
                if userId not in ratings_movie:
                    ratings_movie[userId] = []
                ratings_movie[userId].append(line['rating'])

            result_dict = dict()
            for key, value in ratings_movie.items():
                square_average = (sum(value) / len(value)) ** 2

                sum_square = 0
                for i in value:
                    sum_square += i ** 2

                result = sum_square/len(value) - square_average
                result = round(result, 2)

                result_dict[key] = result

            sorted_items = sorted(result_dict.items(), key=lambda x: x[1], reverse=True)
            return dict(sorted_items[:n])

class Tags:
    def __init__(self, path_to_the_file, limit=1000):
        data = []
        with open(path_to_the_file, 'r', encoding='utf-8') as fin:
            next(fin)
            for i, line in enumerate(fin):
                if i >= limit:
                    break
                list_line = line.strip().split(',')
                userId = int(list_line[0])
                movieId = int(list_line[1])
                tag = list_line[2]
                timestamp = int(list_line[3])
                year = datetime.fromtimestamp(timestamp).year

                dict_data = {
                    'userId': userId,
                    'movieId': movieId,
                    'tag': tag,
                    'timestamp': timestamp,
                    'year': year
                }
            
                data.append(dict_data)
        self.data = data


    def most_words(self, n):
        tags_dict = dict()
        for line in self.data:
            if line['tag'] not in tags_dict:
                tags_dict[line['tag']] = len(line['tag'].split())
        sorted_tags = sorted(tags_dict.items(), key=lambda x: x[1], reverse=True)
        return dict(sorted_tags[:n])

    def longest(self, n):
        tags_dict = dict()
        for line in self.data:
            if line['tag'] not in tags_dict:
                tags_dict[line['tag']] = len(line['tag'])
        sorted_tags = sorted(tags_dict.items(), key=lambda x: x[1], reverse=True)
        return [key for key, value in sorted_tags[:n]]

    def most_words_and_longest(self, n):
        most_words_tags = set(self.most_words(n))
        longest_tags = set(self.longest(n))
        return list(most_words_tags & longest_tags)
        
    def most_popular(self, n):
        tags = [line['tag'] for line in self.data]
        count = Counter(tags)
        return dict(count.most_common(n))
        
    def tags_with(self, word):
        tags_dict = list()
        for line in self.data:
            if line['tag'] not in tags_dict and word.lower() in line['tag'].lower():
                tags_dict.append(line['tag'])
        sorted_tags = sorted(tags_dict)
        return sorted_tags

class Links:
    def __init__(self, path_to_the_file, limit=1000, omdb_api_key=None):
        if omdb_api_key is None:
            raise Exception('Необходимо указать omdb_api_key')

        self.omdb_api_key = omdb_api_key
        self.movie_to_imdb = {}

        with open(path_to_the_file, 'r', encoding='utf-8') as fin:
            next(fin)
            for i, line in enumerate(fin):
                if i >= limit:
                    break
                list_line = line.strip().split(',')
                movieId = int(list_line[0])
                imdbId =  list_line[1]

                if imdbId:
                    self.movie_to_imdb[movieId] = imdbId
    
    def get_movie_info(self, imdb_id):
        try:
            url = f'http://www.omdbapi.com/?i=tt{imdb_id}&apikey={self.omdb_api_key}&plot=short'
            response = requests.get(url, timeout=10)
            data = response.json()

            if data.get('Response') == 'False':
                return {
                    'director': 'N/A',
                    'budget': 'N/A',
                    'gross': 'N/A',
                    'runtime': 'N/A'
                }

            director = data.get('Director', 'N/A')

            budget = data.get('BoxOffice', 'N/A')
            if budget != 'N/A':
                budget = budget.replace('$', '').replace(',', '')

            gross = budget

            runtime = data.get('Runtime', 'N/A')
            if runtime != 'N/A':
                runtime = runtime.replace(' min', '')

            return {
                'director': director,
                'budget': budget,
                'gross': gross,
                'runtime': runtime
            }
        except:
            return {
                    'director': 'N/A',
                    'budget': 'N/A',
                    'gross': 'N/A',
                    'runtime': 'N/A'
                }
    
    def get_imdb(self, list_of_movies, list_of_fields):
        result = []
        for movieId in list_of_movies:
            movieId = int(movieId)
            imdbId = self.movie_to_imdb.get(movieId)
            if imdbId is None:
                continue

            page_data = self.get_movie_info(imdbId)
            fields_data = [page_data.get(field, 'N/A') for field in list_of_fields]
            result.append([movieId] + fields_data)

        result.sort(key=lambda x: x[0], reverse=True)
        return result
        
    def top_directors(self, n):
        if not self.movie_to_imdb:
            return {}
        movies = self.get_imdb(list(self.movie_to_imdb.keys()), ['director'])
        author = []
        for line in movies:
            if line[1] != 'N/A':
                author.append(line[1])
        count = Counter(author)
        return dict(count.most_common(n))
       
    def most_expensive(self, n, movies_titles):
        if not self.movie_to_imdb:
            return {}
        movies = self.get_imdb(list(self.movie_to_imdb.keys()), ['budget'])
        budgets = []
        for move in movies:
            move_id = move[0]
            budget_str = move[1]

            if move_id in movies_titles and budget_str != 'N/A':
                budget = budget_str.replace(',', '').replace('$', '')
                budgets.append((movies_titles[move_id], int(budget)))
            
        budgets.sort(key=lambda x: x[1], reverse=True)
        return dict(budgets[:n])

    def most_profitable(self, n, movies_titles):
        if not self.movie_to_imdb:
            return {}
        movies = self.get_imdb(list(self.movie_to_imdb.keys()), ['budget', 'gross'])
        profits = []
        for move in movies:
            movieId = move[0]
            budget_str = move[1]
            gross_str = move[2]

            if movieId in movies_titles and (budget_str != 'N/A' and gross_str != 'N/A'):
                budget = budget_str.replace(',', '').replace('$', '')
                gross = gross_str.replace(',', '').replace('$', '')
                plus = int(gross) - int(budget)
                profits.append((movies_titles[movieId], plus))

        profits.sort(key=lambda x: x[1], reverse=True)
        return dict(profits[:n])
        
    def longest(self, n, movies_titles):
        if not self.movie_to_imdb:
            return {}
        movies = self.get_imdb(list(self.movie_to_imdb.keys()), ['runtime'])
        runtimes = []
        for move in movies:
            move_id = move[0]
            runtimes_str = move[1]

            if move_id in movies_titles and runtimes_str != 'N/A':
                runtime = runtimes_str.replace('min', '').replace(' ', '')
                runtimes.append((movies_titles[move_id], int(runtime)))
            
        runtimes.sort(key=lambda x: x[1], reverse=True)
        return dict(runtimes[:n])

    def top_cost_per_minute(self, n, movies_titles):
        if not self.movie_to_imdb:
            return {}
        movies = self.get_imdb(list(self.movie_to_imdb.keys()), ['budget', 'runtime'])
        costs = []
        for move in movies:
            movieId = move[0]
            budget_str = move[1]
            runtimes_str = move[2]

            if movieId in movies_titles and (budget_str != 'N/A' and runtimes_str != 'N/A'):
                budget = budget_str.replace(',', '').replace('$', '')
                runtime = runtimes_str.replace('min', '').replace(' ', '')
                cost = int(budget) / int(runtime)
                costs.append((movies_titles[movieId], cost))

        costs.sort(key=lambda x: x[1], reverse=True)
        return dict(costs[:n])
