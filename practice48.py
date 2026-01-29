filename = input("Enter file name: ")

with open(filename, "r") as file:
    lines = 0
    words = 0
    characters = 0

    for line in file:
        lines += 1
        words += len(line.split())
        characters += len(line)

print("Lines:", lines)
print("Words:", words)
print("Characters:", characters)


