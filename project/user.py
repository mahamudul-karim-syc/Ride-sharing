from abc import ABC ,abstractmethod
from ride import RideRequest,RideMatching
class User(ABC):
    def __init__(self,name,email,nid):
        self.name=name
        self.email=email
        self.nid=nid
        self.wallet=0
    @abstractmethod
    def display_profile(self):
        raise NotImplementedError
    
class Rider(User):
    def __init__(self, name, email, nid,current_location,inility_amount):
        super().__init__(name, email, nid)
        self.current_location=current_location
        self.wallet=inility_amount
        self.current_ride=None
        
    def display_profile(self):
        print(f'Rider : {self.name} Email : {self.email}')
    
    def load_cush(self,amount):
        if amount>0:
            self.wallet+=amount
        else:
            print('amount less than 0')
        
    def update_location(self,current_location):
        self.current_location=current_location
        
    def request_ride(self,ride_sharing,distination,vehcile_type):
        ride_request=RideRequest(self,distination)
        ride_matching=RideMatching(ride_sharing.driver)
        ride=ride_matching.find_driver(ride_request,vehcile_type)
        ride.rider=self
        self.current_ride=ride
        print('YAY!! we got ride')
        
    def show_current_ride(self):
        print("Ride Details!!")
        print(f"Rider : {self.name}")
        print(f"Driver : {self.current_ride.driver.name}")
        print(f"Seleted Car : {self.current_ride.vehcile.vehcile_type}")
        print(f"Start Location : {self.current_ride.start_location}")
        print(f"End Location : {self.current_ride.end_location}")
        print(f"Total Cost : {self.current_ride.estimated_fare}")
        
class Driver(User):
    def __init__(self, name, email, nid,current_location):
        super().__init__(name, email, nid)
        self.current_location=current_location
        self.wallet=0
        
        
    def display_profile(self):
       print(f'Driver name :{self.name}')
        
    def accept_ride(self,ride):
        ride.start_ride()
        ride.set_driver(self)  #driver er object
        
    def rech_distination(self,ride):
        ride.end_ride()
        
        
        
        
    

        