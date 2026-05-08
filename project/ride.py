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
        
        
        
    
        