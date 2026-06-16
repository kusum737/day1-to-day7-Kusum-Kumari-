class Animal:
    def breathe(self):
        print("the animal is brathing now")
    
    
class Dog(Animal):
    def bark(self):
        print("The dog is barking in night")

class cat(Animal):
    def meow(self):
        print("the Cat is meowing now")
        
class Pet(Dog,cat):
    def play(self):
        print(" the girl is playing with pet animal")
        
D=Dog()
D.bark()
D.breathe()


C=cat()
C.meow()
C.breathe()

p=Pet()
p.bark()
p.meow()
p.play()
p.breathe()
