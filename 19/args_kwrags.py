# def sum(*args):
#     total=0
#     for item in args:
#         total+=item
#     return total
# print(sum(10,20,30,40))



# def sum(**kwargs):
#     total=0
#     for item in kwargs.values():
#         total+=item
#     return total
# print(sum(a=10,b=20,c=30,d=40))



def fun1(*args,**kwargs):
    print(args)
    print(kwargs)

fun1(1,2,3,4,5,a=1,b=2,c=3)