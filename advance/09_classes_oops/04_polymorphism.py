# polymorphism:-
# it allow the same function or method to behave differently depends on object calling

# 2 types:-
# 1. compile time (method overloading) (it can be done by default parameter, variable, length arguments)
# 2. run time (method over riding) ( defining method in parent class & redefining them in a child class)

# over riding ------------------------------------------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")
        super().sound()


my_dog = Dog()
my_dog.sound()




# over loading -------------------------------------------------------------------


class MathOperation:
    def add(self, a, b ,c = 10):
        return a + b + c
    
obj = MathOperation()
print(obj.add(2,3))
print(obj.add(2,3,2))
