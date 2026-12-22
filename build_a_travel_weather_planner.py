# For this lab, I used conditional statements to determine whether commuting is possible based on the weather, the distance to travel, and the availability of a vehicle.
distance_mi = 10
is_raining = True
has_bike = True
has_car = False
has_ride_share_app = True
if distance_mi == 0:
    print('False')
elif distance_mi <= 1 and is_raining == True:
    print('False')
elif distance_mi <= 1 and is_raining == False:
    print('True')
elif distance_mi <= 6 and (has_bike == True and is_raining == False):
    print('True')
elif distance_mi <= 6 and (has_bike == False and is_raining == True):
    print('False')
elif distance_mi <= 6 and (has_bike == False and is_raining == False):
    print('False')
elif distance_mi > 6 and has_car == True or has_ride_share_app == True:
    print('True')

else:
    print('False')
