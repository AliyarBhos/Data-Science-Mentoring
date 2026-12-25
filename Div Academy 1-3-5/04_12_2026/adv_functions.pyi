# add = lambda a, b: a + b
# power = lambda a: a**2

# print(power(add(5, 3)))

# exam = [
#     ('Meth', 6), 
#     ('Manear Math', 5), 
#     ('Programming', 8)
# ]

# sorted_by_credit = sorted(exam, key=lambda exam:exam[1])
# sorted_by_first_letter = sorted(exam, key=lambda exam:exam[0])

# print(sorted_by_credit)
# print(sorted_by_first_letter)


# ages = [23, 20, 24, 12]
# first_num_cube = map(lambda ages: (ages // 10)**3, ages)

# print(list(first_num_cube))


# ages = [23, 20, 24, 12]
# filter = filter(lambda ages: ages >= 20, ages)

# print(list(filter))

# from functools import reduce

# ages = [23, 20, 24, 12]

# sum = reduce(lambda x, y: x + y, ages)
# condition = reduce(lambda x, y: (x // 10 + x % 10) * (y // 10 + y % 10), ages)

# print(sum)
# print(condition)