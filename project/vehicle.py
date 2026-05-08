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
        
        