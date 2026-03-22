class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def sum(self,p):
        return self.x+p.x,self.y+p.y
    def print_point(self):
        print(f"X is {self.x} and Y is {self.y}")
    def __add__(self,p):
        return self.x+p.x,self.y+p.y    
    
p1=Point(1,2)
p2=Point(3,4)
print(p1.sum(p2))
# print(p1+p2)
p=p1.sum(p2)

    
    