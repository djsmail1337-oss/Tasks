def sum_numeric_values(records, field):
    sum = 0
    for record in records:
        value = record.get(field)
        if isinstance(value, (int, float)):
            sum += value
    return sum
records = [
    {'name': 'A', 'price': 100},
    {'name': 'B', 'price': 150.5},
    {'name': 'C', 'price': 200},
]
result = sum_numeric_values(records, 'price')
print(f"Сумма цен: {result}")