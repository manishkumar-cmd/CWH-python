# while True:
#     try:
#         a=int(input("Enter a number: "))
#         b=int(input("Enter a number: "))
#         print(f"the division is : {a/b}")
#     except ValueError:
#         print("Invalid input. Please enter a valid number.")
#     except ZeroDivisionError:
#         print("Cannot divide by zero.")
#     except Exception as e:
#         print(f"An error occurred: {e}")
#     finally:
#         print("Loop ended")


a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
print(f"the division is : {a/b}")

if b==0:
    raise ValueError("Cannot divide by zero.")
print(f"the division is : {a/b}")








