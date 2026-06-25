# class Athlete:
#     def __init__(self,name, age, sport):
#         self.name = name
#         self.age = age
#         self.sport = sport
#
#     def intreduce(self):
#         print(f"my name is {self.name} I am {self.age} years old an d he is an athlete ")
#
#     def describe(self):
#         print(f"{self.name} competes in {self.sport}")
#
#
# class Runner(Athlete):
#     def __init__(self,name ,age):
#         super().__init__(name,age,"running")
#
# class Cyclist(Athlete):
#     def __init__(self,name, age, bike_brand):
#         super().__init__(name,age,"cyclist")
#         self.bike_brand = bike_brand
#
#     def describe_gear(self):
#         print( f"Cyclist {self.name} rides a {self.bike_brand}.")
#
# class Swimmer(Athlete):
#
#     pass
#
#
# a= Cyclist("hila",67,"bmx")
# a.intreduce()
# a.describe_gear()


#4
# class Athlete():
#     def __init__(self,name, country):
#         self.name = name
#         self.country =country
#
#     def greet(self):
#         print(f"{self.name} represents {self.country}")
#
#     def warm_up(self):
#         print(f"{self.name} is warming up")
#
#     def compete(self):
#          print(f"{self.name} competes in")
#
# class Swimmer(Athlete):
#     def __init__(self,name, country, stroke_style):
#         super().__init__(name ,country)
#         self.stroke_style =stroke_style
#
#     def compete(self):
#         print(f"{self.name} competes in {self.stroke_style}")
#
# class Runner(Athlete):
#     def __init__(self,name , country, best_distance):
#         super().__init__(name, country)
#         self.best_distance = best_distance
#
#
# class Cyclist(Athlete):
#     def __init__(self,name ,country, race_type):
#         super().__init__(name,country)
#         self.race_type = race_type
#
#     def compete(self):
#         print(f"{self.name} competes in {self.race_type} ")
#
# a= Swimmer("Lior", "Israel", "freestyle")
# a.warm_up()
a.compete()