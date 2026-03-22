# map

from functools import reduce
numbers=[1,2,3,4,5,6]

def square(x):
    return x*x

# new = list(map(square,numbers))
new = list(map(lambda x:x*x,numbers))
print(new)



### filter

# def is_even(x):
#     return x%2==0

# new = list(filter(is_even,numbers))
# print(new)

def greater_than_3(x):
    if x>3:
        return True
    else:
        return False
a=[1,4,3,4,5,6,5,4,555,99]
new = list(filter(greater_than_3,a))
print(new)


# reduce

# def add(x,y):
#     return x+y

# new = reduce(add,numbers)
# print(new)


a=[1,2,3,4,5,6]
def sum(a,b):
    return a+b
c = reduce(sum,numbers)
print(c)