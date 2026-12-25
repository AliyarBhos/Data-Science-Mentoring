'''def mean(*args):
    total = 0
    count = len(args)

    for i in range(0, count):
        total += args[i]

    mean = total / count

    return mean    

print(mean(1, 2, 3, 4, 5, 6))'''

'''
def salary(**div):

    for key, val in div.items():
        print(f'{key} -- {val}')

dict1 = {
    'Data Scientist': 2000,
    'Data Analytics': 1500,
    'QA': 1300,
    'Pentester': 3000
}        

salary(**dict1)'''

'''
ages = [12, 34, 23, 35]
iter_age = iter(ages)
print(next(iter_age))
print(next(iter_age))
print(next(iter_age))
print(next(iter_age));print(next(iter_age))
'''


def square_generator(nums):
    for i in nums:
        yield i * i


'''
my_nums = [1, 2, 3, 4, 5]
squares = square_generator(my_nums)

print(next(squares)) 
print(next(squares))  
print(next(squares))  
print(next(squares))  
print(next(squares));print(next(squares)) 
'''

'''
def increase_by_one(f):
	def g(x):
		return f(x+1)
	return g

@increase_by_one
def f(x):
    return x**2

print(f(2))
'''

'''
from pathlib import Path

p = Path('02_12_2026/Review.docx')

print(p)
print(p.exists())

p.write_text('Hello World')
'''
'''
from collections import Counter

my_list = ['a', 'b', 'c', 'a', 'b', 'a']

counts = Counter(my_list)
print(counts['c'])
'''
from collections import Counter, defaultdict

# dict1 = {
#     'Data Scientist': 2000,
#     'Data Analytics': 1500,
#     'QA': 1300,
#     'Pentester': 3000
# }  

'''
dict1 = defaultdict(int)
dict1['teacher'] = 100

print(dict1) 
print(dict1['doctor'])
print(dict1)
dict1['doctor'] = 100
print(dict1)
'''

'''
import random

print(random.random())
print(random.randint(1, 10))

names = ['Aslan', 'Sevda', 'Zahra']
sweet = ['penguin', 'cat', 'parrot']

print(random.choice(names))

random.shuffle(names)
random.shuffle(sweet)

for i in range(len(names)):
    print(names[i], '-', sweet[i])
'''