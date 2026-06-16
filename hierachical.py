class father:
    def property(self):
        print("Father has own property")
        
    def money(self):
        print("father has own money")
        
# child1 class

class son(father):
    def cricket(self):
        print("playing the cricket")
        
#child 2

class daughter(father):
    def dance(self):
        print("playing dancing")
#child3

class youngson(father):
    def gaming(self):
        print("plays game")
        
s=son()
s.property()
s.cricket()

d=daughter()
d.property()
d.dance()

y=youngson()
y.property()
y.gaming()

    