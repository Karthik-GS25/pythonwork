# 08 building height

# Suppose a student stand 50 meters away from the building ans observes the top at an angle of elevations of 40 degrees
# using: tan(0) = height/distance

import math

distance = 50
angle = 40

radian = math.radians(angle)
height = distance * math.tan(radian)

print("height of building is: ", height, "m")
