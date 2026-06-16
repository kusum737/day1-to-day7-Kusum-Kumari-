class Grandfather:
    def property(self):
        print("Grandfather's Property")

class Father(Grandfather):      # Multilevel part
    def business(self):
        print("Father's Business")

class Mother:
    def gold(self):
        print("Mother's Gold")

class Child(Father, Mother):    # Multiple inheritance part
    def own_money(self):
        print("Child's Own Money")


c = Child()

c.property()
c.business()
c.gold()
c.own_money()