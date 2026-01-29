pairs = [(2, 3), (4, 5), (6, 7)]
multiply = lambda x: x[0] * x[1]
result = list(map(multiply, pairs))
print(result)
