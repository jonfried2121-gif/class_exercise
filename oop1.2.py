
#exercise_1
# class Person:
#     def __init__(self,name,age,city):
#         self.name = name
#         self.age = age
#         self.city = city
#     def introduce(self):
#         print(f"hello i am {self.name} my age is {self.age} and i live in {self.city}", end=" ")
#
#     def have_birthday(self):
#         self.age += 1
#         print(f"happy birth day now i am {self.age} years old")
#
# class Student(Person):
#     def __init__(self, id, grade, name, age, city):
#         super().__init__(name, age, city)
#         self.id = id
#         self.grade = grade
#     def study(self):
#         print(f"{self.name} learns in {self.grade}")
#
#     def introduce(self):
#         super().introduce()
#         print(f" I am in {self.grade} grade")
#
#     def advanced_grade(self):
#         self.grade += 1
#
# class Teacher(Person):
#     def __init__(self,name,age,city,subject,years_experience):
#         super().__init__(name,age, city)
#         self.subject =subject
#         self.years_experience=years_experience
#     def teach(self):
#         print(f"{self.name} teaches {self.subject} for {self.years_experience} years")
#     def introduce(self):
#         super().introduce()
#         print(f" I teach {self.subject}")
#     def gain_experience(self):
#         self.years_experience += 1
#
# class Principal(Person):
#     def __init__(self,name,age,city,years_as_principal):
#         super().__init__(name,age,city,)
#         self.years_as_principal =years_as_principal
#     def manage(self):
#         print(f"{self.name} mange the place for {self.years_as_principal}")
#     def introduce(self):
#         super().introduce()
#         print(",I mange an institution")
#     def add_management_experinence(self):
#         self.years_as_principal += 1




# a = Person("jonathan",23, "petach tiqva")
# a.introduce()
# b=Person("yael",23, "cyprus")
# b.introduce()
# c=Person("arak",19, "jerusalem")
# c.introduce()
# a.have_birthday()
# d =Principal("hila",56,"ramle",8)
# d.introduce()


#exercise_2
# class Mosad:
#     def __init__(self, name, type, student_count, city):
#         self.name = name
#         self.type = type
#         self.student_count = student_count
#         self.city = city
#
#     def print_detail(self):
#         print(f"the name is {self.name} and the school is {self.type} tha student count is {self.student_count} and it is in {self.city}")
#
#     def add_student(self,num):
#         self.student_count += num
#
#     def remove_student(self,num):
#         if self.student_count >=1:
#             self.student_count -= num


# sc=Mosad("horev", "school",80, "ramat gan")
# sc.remove_student(20)
# sc.print_detail()
# aa=Mosad("hbar ilan", "university",600, "ramat gan")
# aa.add_student(50)
# aa.print_detail()

#exersice 3

