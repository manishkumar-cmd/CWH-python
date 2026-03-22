# def greet():
#     print("Hello, Python Learner!")
# greet()
# greet()


# def square(a):
#     return a*a
# print(square(5))
# print(square(6))
# print(square(7))


# def full_name(first, last):
#     return first + " " + last
# print(full_name("Manish", "Jangir"))


# def calculate_area(length, width=10):
#     return length * width
# print(f"The area of the rectangle is {calculate_area(5)}")
# print(calculate_area(5))


# add=lambda x,y: x+y
# print(add(5, 6))


# square=lambda x: x*x
# list1=[1,2,3,4,5]
# print(list(map(square,list1)))


# def factorial(n):
#     if n==0:
#         return 1
#     else:
#         return n * factorial(n-1)
# print(factorial(5))


# def sum_of_digits(n):
#     if n==0:
#         return 0
#     else:
#         return n%10 + sum_of_digits(n//10)
# print(sum_of_digits(123))


# import math
# a=math.sqrt(16)
# b=math.sin(math.radians(90))
# print(a)
# print(b)


# import requests
# response=requests.get("https://api.github.com")
# print(response.status_code)
# print(response.json())


# def increment():
#     counter=0
#     counter+=1
#     print(counter)
# increment()


# def multiple(a,b):
#     '''multiple two numbers
#     parameters:
#     a(int): first number
#     b(int): second number
#     '''
#     return a*b
# print(multiple(5,6))
# print(multiple.__doc__)


# def fibonacci(n, a=0, b=1):
#     if n == 0:
#         return
#     print(a, end=' ')
#     if n == 1:
#         print()  # Newline after single number
#         return
#     fibonacci(n-1, b, a + b)


# def safe_divide(a, b):
#     if b == 0:
#         return "cannot divided by zero"
#     return a / b


# from my_utily import is_even

# # Test cases
# print(is_even(4))   # True
# print(is_even(7))   # False
# print(is_even(0))   # True
