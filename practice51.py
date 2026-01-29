students = {
    "Amit": 82,
    "Neha": 74,
    "Ravi": 90,
    "Priya": 68,
    "Karan": 76
}
print("Students who scored above 75:")
for name, score in students.items():
    if score > 75:
        print(name)
