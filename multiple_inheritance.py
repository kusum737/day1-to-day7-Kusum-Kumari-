class camera:  # super class
    def click_photo(self):
        print("Photos is clicked")
        
class Phone: # parent class
    def call(self):
        print("calling")
        
class smartPhone(camera,Phone): # child class
    def browser(self):
        print("Browsing the internet")
        
        
    # create the object
    
s=smartPhone()
s.click_photo()
s.call()
s.browser()

    