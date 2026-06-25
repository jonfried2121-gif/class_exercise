# class BankAccount:
#     def __init__(self,account_number,account_holder,balance):
#         self.account_number=account_number
#         self._account_holder = account_holder
#         self.__balance = balance
#
#     def deposit_amount(self,dep):
#         self.__balance += dep
#
#     def withdraw(self,amount):
#         if self.__balance > amount:
#             self.__balance -= amount
#
#     def get_balance(self):
#         print(f"the balance is {self.__balance}")
#
#
# s1=BankAccount(243534, "jon",20000)
# s1.withdraw(13000)
# s1.get_balance()
# 
# class Vehicle:
#     def __init__(self,model, color, speed):
#         self.model = model
#         self._color = color
#         self.__speed = speed
#
#     def accelerate(self,speed_increase):
#         self.__speed += speed_increase
#
#     def brake(self,speed_decrease):
#         if self.__speed > speed_decrease:
#             self.__speed -= speed_decrease
#
#     def get_speed(self):
#         print(self.__speed)
#
#     def get_color(self):
#         print(self._color)
#
# class Car(Vehicle):
#     def __init__(self,model,color,speed,max_speed):
#         super().__init__(model,color,speed)
#         self.__max_speed = max_speed
#         self.speed = 0
#
#     def accelerate(self,speed_increase):
#         if self.speed + speed_increase < self.__max_speed:
#             self.speed += speed_increase
#
#     def get_max_speed(self):
#         print(self.__max_speed)
#
#
# class DigitalSafe:
#     def __init__(self,safe_id):
#         self._safe_id = safe_id
#         self.__code = 1234
#         self.__is_locked = False
#         self.__attempt_count = 0
#
#     def try_unlock(self,user_code):
#         if self.__attempt_count < 3:
#             if self.__code == user_code:
#                 self.__is_locked = False
#                 self.__attempt_count = 0
#             else:
#                 self.__attempt_count += 1
#
#     def is_locked(self):
#         print(self.__is_locked)
#
#     def lock(self):
#         self.__is_locked = True
#
#     def get_attemps_left(self):
#         print(3 - self.__attempt_count)
#
#     def reset_attempt(self):
#         if self.__is_locked :
#             self.__attempt_count = 0
#
#
# s= DigitalSafe("1243535")
# s.try_unlock(3546)
# s.get_attemps_left()
# s.try_unlock(1234)
# s.get_attemps_left()
# s.lock()
# s.is_locked()
