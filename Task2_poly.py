class mobilePhone:
    def __init__(self):
        self.__battery=100
        
        
    
    
    def charge(self):
        self.__battery +=10
        
        print("phone charged")
        
    def use_phone(self):
        self.__battery -=10
        print("phone battery is 90")
        
    def check_battery(self):
        print("Battery: ",self.__battery)
        


phone=mobilePhone()
phone.charge()
phone.check_battery()
phone.use_phone()
phone.check_battery


        
               