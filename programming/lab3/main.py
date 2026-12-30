d = {"Сталин": 90, "Петров": 92,"Сидоров": 78,"Кузнецов": 95,"Смирнова": 88,"Васильев": 70,"Михайлова": 99}
keys = list(d.keys())

for name, rating in d.items():
    print({name}, {rating})

print('_______________')
query_name = "Петров"
if query_name in d:
    print({query_name}, {d[query_name]})
else:
    print({query_name})

inverted_dict = {rating: name for name, rating in d.items()}

for rating, name in inverted_dict.items():
    print( {rating}, {name})

# Лабораторная 3: доработка в ветке feature/lab3-programming

# доработка в ветке feature/lab3-programming
