items = [1,2,2,3,4,4,5]
items2 = []
for i in items:
    if i not in items2:
        items2.append(i)
print(items2)