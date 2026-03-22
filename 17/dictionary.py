marks={'harry':100,'rohan':90,'mohit':80}
print(marks,type(marks))
print(marks['harry'])
marks['rahul']=70
print(marks)
print(marks.keys())
print(marks.values())
print(marks.items())
marks.update({'rahul':70})
print(marks)
marks.pop('rahul')
print(marks)
marks.popitem()
print(marks)
marks.clear()
print(marks)
del marks
