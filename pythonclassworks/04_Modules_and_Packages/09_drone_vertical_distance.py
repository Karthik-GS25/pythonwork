# 09 drone vertical distance

# suppose a drone travels 200 meters at an angle of 60 degrees
# find the vertical distance

import math

distance = 200
angle = 60

radian = math.radians(angle)
vertical_distance = distance * math.sin(radian)
print("Vertical height is: ", vertical_distance, "m")
