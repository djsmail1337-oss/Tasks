data = {"a": 15, "b": 5, "c": 20, "d": 8, "e": 12}
data2 = {}
for key, i in data.items():
    if i > 10:
        data2[key] = i
print(data2)  # {'a': 15, 'c': 20, 'e': 12}