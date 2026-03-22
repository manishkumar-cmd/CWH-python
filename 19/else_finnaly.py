# try:
#     a=345/0

# except Exception as e:
#     print(e)
# else:
#     print("No error occurred")

try:
    a=int(input("Enter a number: "))
    b=int(input("Enter a number: "))
    print(f"the division is : {a/b}")
except Exception as e:
    print(e)
else:
    print("No error occurred")
finally:
    print("Loop ended")