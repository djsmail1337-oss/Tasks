grades = {"Математика": 5, "Физика": 4, "Химия": 5, "История": 3}
max_grade = max(grades, key=grades.get)
print(max_grade) 