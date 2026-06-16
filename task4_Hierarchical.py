class Vehicle:
    def start(self):
        print("the vehicle is start now")
    def stop(self):
        print("The vehicle is now stop")

class bus(Vehicle):
    def route(self):
        print("buses route is very long")

class bike(Vehicle):
    def wheelie(self):
        print("the bike wheelie is 2 only")
class Car(Vehicle):
    def music(self):
        print("music play inside the car ")
        
obj=bus()
obj.start()
obj.stop()
obj.route()

b=bike()
b.start()
b.stop()
b.wheelie()

c=Car()
c.start()
c.stop()
c.music()
