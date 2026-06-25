#
#
#
# class BankAccount:
#     def __init__(self,account_num, initial_balance=0):
#         self._account_num = account_num
#         self.__balance = initial_balance
#         self._transaction_count = 0
#
#     @property
#     def balance(self):
#         return self.__balance
#
#     @property
#     def account_number(self):
#         return self._account_num
#
#     def deposit(self,amount):
#         if amount <=0:
#             print("the deposit has to be positive")
#         else:
#             self.__balance += amount
#             self._transaction_count += 1
#
#     def withdraw(self,amount):
#         if amount > 0 and self.__balance - amount > 0:
#             self.__balance -= amount
#             self._transaction_count += 1
#         else:
#             print("you cannot withdraw this amount")
#
#     def get_transaction_count(self):
#         print(self._transaction_count)
#
# j= BankAccount("54trt6r")
# print(j.account_number)
# print(j.balance)
#
#
# class Person:
#     def __init__(self,age, name):
#         self.age = age
#         self.name = name
#
#     @property
#     def name(self):
#         return self.name
#
#     @name.setter
#     def name(self, new_name):
#         if  isinstance(new_name,str):
#             if new_name == "":
#                 print("the name cant be empty")
#             else:
#                self.name = new_name
#         else:
#             print("the name has to be a string")
#
#     @property
#     def age(self):
#         return self.age
#
#     @age.setter
#     def age(self,new_age):
#         if isinstance(new_age,int):
#             if new_age >=0 and new_age <= 150:
#                 self.age= new_age
#             else:
#                 print("the age has to be between 0 to 150")
#         else:
#             print("the age has to be a full number")
#
#     @property
#     def category(self):
#         if self.age < 13:
#             return "child"
#         elif self.age > 13 and self.age < 19:
#             return "teenager"
#         elif self.age >19 and self.age < 64:
#             return "adult"
#         elif self.age > 64:
#             return "elderly"

# class User:
#     user_count = 0
#     users_list=[]
#
#     def __init__(self,username, email,password):
#         self.username = username
#         self.email = email
#         self._password_hash = User.__hash_password(password)
#         User.users_list.append(username)
#         User.user_count += 1
#
#     @staticmethod
#     def __hash_password(pas):
#         return str(hash(pas))
#
#     @staticmethod
#     def is_valid_mail(email):
#         if "@." in email:
#             return True
#         else:
#             return False
#
#     @staticmethod
#     def is_strong_password(pas):
#         big =False
#         small = False
#         num =False
#         if len(pas) < 8:
#             return False
#         for char in pas:
#             if char.isdigit():
#                 num = True
#
#             elif char.islower():
#                 small = True
#
#             elif char.isupper():
#                 big = True
#
#         return num and small and big
#
#
#
#
#     @staticmethod
#     def create_user_saftey(user_name, email, password):
#         if User.is_valid_mail(email) and User.is_strong_password(password):
#             print("new user created")
#             return User(user_name,email,password)
#         else:
#             print("error could not create new user")
#             return None
#
#     @classmethod
#     def get_user_count(cls):
#         return cls.user_count
#
#     @classmethod
#     def find_user_by_name(cls,username):
#         if username in cls.users_list:
#             return username
#         return None
# segal = User("fdreg4","jon@.gdg","tfef22")
# print(User.is_strong_password("434rerJ5577"))
# print(User.get_user_count())
# User.create_user_saftey("tgfef","dtfgvg@.jh","dgdg53DDkkk")
#

# class Rectangle:
#     def __init__(self,width,height):
#         self._width = width
#         self._height = height
#
#     @property
#     def width(self):
#         return self._width
#
#     @width.setter
#     def width(self,new_wid):
#         if new_wid <= 0:
#             print("error, the width must be positive")
#         else:
#             self._width = new_wid
#
#     @property
#     def height(self):
#         return self._height
#
#     @height.setter
#     def height(self,new_hig):
#         if new_hig <= 0:
#             print("error, the height must be positive")
#         else:
#             self._height = new_hig
#
#     @property
#     def area(self):
#         return self._width * self._height
#
#     @property
#     def perimeter(self):
#         return self._height * 2 + self._width * 2
#
#     @property
#     def is_square(self):
#         return self._width == self._height
#
#
#
#     @staticmethod
#     def create_square(side):
#         return Rectangle(side,side)
#
#     @staticmethod
#     def compare_areas(rect1,rect2):
#         if rect1.area > rect2.area:
#             print(rect1.area,"is bigger")
#
#         elif rect1.area < rect2.area:
#             print(rect2.area,"is bigger")
#
#         elif rect1.area == rect2.area:
#             print("they are equal")
#
# s1=Rectangle(45,78)
#
# s2=Rectangle(20,10)
# Rectangle.compare_areas(s1,s2)
#

class Product:
    tax_rates ={'food':0.0, 'books':0.12, 'electronics':0.17, 'clothing':0.17, 'other':0.17 }
    def __init__(self,base_price, category,name= 'other',discount_precent = 0 ):
        self._base_price = base_price
        self.category = category
        self.name = name
        self._discount_percent = discount_precent



    @property
    def base_price(self):
        return self._base_price

    @base_price.setter
    def base_price(self,new_p):
        if new_p <= 0:
            print("the baseprice cant be negative")
        self._base_price = new_p

    @property
    def category_c(self):
        return self.category

    @category_c.setter
    def category_c(self,new_c):
        if new_c not in Product.tax_rates:
            print("no valid category")
        self.category=new_c


    @property
    def discount_percent(self):
        return self._discount_percent

    @discount_percent.setter
    def discount_percent(self,new_dis):
        if new_dis > 100 and new_dis < 0:
            print("error discount has to be between 0 to 100")
        self._discount_percent= new_dis

    @property
    def price_after_discount(self):
        return self._base_price *(1 - self._discount_percent / 100)

    @property
    def tax_amount(self):
       return self.price_after_discount * (1- Product.tax_rates[self.category])

    @staticmethod
    def get_tax_rates(category):
        if category in Product.tax_rates:
            return Product.tax_rates[category]
        return Product.tax_rates['other']

    @staticmethod
    def calculate_bulk_discount(quantity, unit_price):
        if quantity >= 100:
            return unit_price * quantity * 0.85
        elif quantity <100 and quantity > 50:
            return unit_price * quantity * 0.90
        elif quantity <50 and quantity > 10:
            return unit_price * quantity * 0.95
        elif quantity <10:
            return unit_price * quantity
a1=Product(23,'books','other',34)
print(a1.get_tax_rates('books'))
print(a1.price_after_discount)
print(a1.tax_amount
      )







