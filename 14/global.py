def sum(a,b):
    print("hey i am summing")
    c=a+b
    global z
    z=0
    return c
z=3
print(sum(5,6))
print(z)