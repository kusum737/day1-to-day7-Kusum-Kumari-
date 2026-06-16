class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name} is eating")


class Dog(Student):
    def __init__(self, name, age):
        super().__init__(name, age)

    def bark(self):
        print(f"{self.name} says woof")


d = Dog("Bruno", 3)
d.eat()
d.bark()