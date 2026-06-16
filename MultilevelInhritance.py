class Grandfather:
    def Property(self):
        print("Acquire the property!")

class father(Grandfather):
    def business(self):
        print("father has a property")
        
class child(father):
    def money(self):
        print("child has own money")
        
c=child()
c.Property()
c.business()
c.money()