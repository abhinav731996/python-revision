# Abstraction:-

# to impliment we use 2 types 
# 1. abstract class
# 2. abstract method

# hiding complex details & showing only essential features 
from abc import ABC, abstractmethod

class Student(ABC):
    @abstractmethod
    def registration(self):
        pass

    @abstractmethod
    def search(self):
        pass
    
    def updateStudent(self):
        print("this is update of data")

    
class Fresher(Student):
    def registration(self):
        print("this is registration")

    def name(self):
        print("this is name funtion")
    
    def search(self):
        print(" this is search")

ob = Fresher()
ob.name()
ob.search()
ob.registration()
