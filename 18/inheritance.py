# class animal:
#     def __init__(self,name):
#         self.name=name
#         print("animal created")
# class dog(animal):
#     def __init__(self,name):
#         self.name=name
#         print("dog created")
# dog=dog("buddy")
# print(dog.name)


class Animal:
    location="china"
    def __init__(self,name):
        self.name=name
        print("Generic animal sound")
class dog(Animal):
    def speak(self):
        # super.__init__()
        print("hoow hoow !!")

d= dog ("bruno")
d.speak()
# print(d.location)

