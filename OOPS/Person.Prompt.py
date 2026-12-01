# class Person:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def getAge(self):
#         return self.age


# p1 = Person("Sonal", 10)

# p_name = p1.name
# p_age = p1.getAge()

# print("Name =", p_name)
# print("Age =", p_age)



# class Person:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def getAge(self):
#         return self.age


# p1 = Person("sonal", 10)

# p_name = p1.name
# print("Name =", p_name)

# p_age = p1.getAge()  # Get age by using function
# print("Age =", p_age)






import math

class Circle:

    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        area = math.pi * self.radius * self.radius
        return area


r = float(input("Enter the radius of circle: "))

c1 = Circle(r)

print("Area of circle =", c1.calculate_area())








