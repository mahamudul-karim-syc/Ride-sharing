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
