class School: # super class
    def infrasturucture(self):
        print("school's infrastructure is good")
class Department(School):# parent class
    def department_name(self):
        print("Department name is computer science")
class classroom(Department): # child class
    def total_students(self):
        print("Total student are 500")
c=classroom()
c.infrasturucture()
c.department_name()
c.total_students()
        