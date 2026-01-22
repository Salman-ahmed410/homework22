import math

radius = int(input("give the radius of the circle: "))
def findthecircumference(radiusofthecircle):
    circum = 2 * math.pi * radiusofthecircle
    return circum

print("the circumference is :", findthecircumference(radius))