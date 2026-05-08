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
        
        
from datetime import datetime
from vehicle import Car,Bike
class RideSharing:
    def __init__(self,company_name):
        self.company_name=company_name
        self.riders=[]
        self.driver=[]
        self.rides=[]
        
    def add_riders(self,riders):
        self.riders.append(riders)
        
    def add_drivers(self,drivers):
        self.driver.append(drivers)
    
    def __str__(self):
        return f'Company name :{self.company_name} with  total riders : {len(self.riders)} and total driver : {len(self.driver)}'
        
                                                                                                                                           
class Ride:
    def __init__(self,stat_loction,ent_location,vehcile_type,vehcile):
        self.start_location=stat_loction
        self.end_location=ent_location
        self.driver=None
        self.rider=None
        self.start_time=None
        self.ent_time=None
        self.estimated_fare=self.calculate_fare(vehcile_type)
        self.vehcile_type=vehcile_type
        self.vehcile=vehcile
        
    def set_driver(self,driver):
        self.driver=driver
        
    def start_ride(self):
        self.start_tima=datetime.now()
        
    def end_ride(self):
        self.ent_time=datetime.now()
        self.rider.wallet -= self.estimated_fare
        self.driver.wallet += self.estimated_fare
        
    def calculate_fare(self,vehcile):
        distance=10
        fare_per_km={
            'car':30,
            'bike':20,
            'cng':25
        } 
        return distance*fare_per_km.get(vehcile,0)
    
    def __repr__(self):
        return f'Ride details started {self.start_location} to {self.end_location}'
    
    
    

    
class RideRequest:
    def __init__(self,rideer,end_location):
        self.rideer=rideer
        self.end_location=end_location
        
        
class RideMatching:
    def __init__(self,drivers):
        self.available_drivers=drivers
        
    def find_driver(self,ride_request,vehcile_type):
        if len(self.available_drivers)>0:
            print('looking for drivers....')
            driver=self.available_drivers[0]
            
         
            if vehcile_type=='car':
                vehicle=Car('car','12354hq',30)
            elif vehcile_type=='bike':
                vehicle=Bike('motobike','15645H',50)
            
            ride=Ride(ride_request.rideer.current_location,
                      ride_request.end_location,vehcile_type,vehicle)
        
            driver.accept_ride(ride)
            
            return ride
        
from abc import ABC
class Vehicle(ABC):
    spred={
        'car': 100,
        'bike':80,
        'cng':50
    }
    def __init__(self,vehcile_type,number_plet,rete):
        self.vehcile_type=vehcile_type
        self.number_plate=number_plet
        self.rate=rete
        
class Car(Vehicle):
    def __init__(self, vehcile_type, number_plet, rete):
        super().__init__(vehcile_type, number_plet, rete)
        
class Bike(Vehicle):
    def __init__(self, vehcile_type, number_plet, rete):
        super().__init__(vehcile_type, number_plet, rete)
        
from user import Rider,Driver
from ride import Ride ,RideRequest,RideMatching,RideSharing
from vehicle import Car,Bike

niye_jao=RideSharing('Neye Jao')
karim=Rider('karim','email@',12345,'dinajpur',12000)
niye_jao.add_riders(karim)
Mahamudul=Driver('Mahamudul','mahamudul@',24634,'dinjpur')
niye_jao.add_drivers(Mahamudul)


karim.request_ride(niye_jao,'birol','car')
karim.show_current_ride()
Mahamudul.rech_distination(karim.current_ride)

print(niye_jao)
 
        
    
             
        
    

        
