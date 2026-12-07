NUM_TOSSES = 3

DATA_FILE = 'data.csv'

TEMPLATE_REPORT = '''В нашем эксперименте с подбрасыванием монеты из {total} наблюдений {tails} 
раз выпала решка и {eagle} раз — орёл. Вероятности составляют {percent_tails:.0%} и {percent_eagle:.0%} соответственно. 
Мы прогнозируем, что в следующих {steps} наблюдениях решка выпадет {predicted_tails} раз, а орёл — {predicted_eagles} раз.'''