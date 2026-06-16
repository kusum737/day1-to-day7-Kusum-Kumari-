class Teacher:
    def teach(self):
        print("teacher teach the student")
        
class principal:
    def manage_school(self):
        print("Principal manage the school")
class headmaster(Teacher,principal):
    def take_assembly(self):
        print("headmaster take the assembly")

# create oblect 
ht=headmaster()
ht.teach()
ht.manage_school()
ht.take_assembly() 