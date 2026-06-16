class person:  # parent clASS
    def walk(self):
        print("Person is walking")
    def talk(self):
        print("person is talking")
        
class Student(person):#child class
    def study(self):
        print("Student is studying")
    def attend_class(self):
        print("student is attending the class")
s=Student()
 # calling method
s.walk()
s.talk()
s.study()
s.attend_class()
 
     