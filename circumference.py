import math
def circumference(radius):
    perimeter = 2*radius*math.pi
    return perimeter
num = float(input("Enter your number: "))
print(f"The circumference is {circumference(num)}")