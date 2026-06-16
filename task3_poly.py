from abc import ABC, abstractmethod
class vehicle(ABC):
    
    
    @abstractmethod
    def start(self):
        pass
        
        
    @abstractmethod
    def stop(self):
        pass
        
        
class Car(vehicle):
    def start(self):
        print("The vehicle is start")
    
    def stop(self):
        print("The vehicle is stop")
        