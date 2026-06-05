# encapsulation:-
# hiding internal data & logic using classes & access method


class Student:
    def __init__(self):
        self.__id = 101                 #private
        self._name = "Abhinav"          #protected
        self.age = 26                   #public

    def displayStudent(self):
        print("studentID: ", self.__id)
        print("studentName: ", self._name)
        print("age: ", self.age)
        

data = Student()
data.__id = 102
data._name = "sahil"
data.age = 22

print(data.__id)
print(data._name)
print(data.age)