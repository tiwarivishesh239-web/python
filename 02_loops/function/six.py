import math


def circle_stats(radius):
    area = math.pi*radius**2
    circumference = math.pi*radius*2
    return area , circumference


a,b  = circle_stats(3)

print("area:", a , "circumference:", b)


#print(circle_stats(3))



#find area and circumference of  a circle