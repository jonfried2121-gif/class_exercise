#1
import random


class Animal:
    def __init__(self,legs,digest_system,color,weight):
        self.legs=legs
        self.digest_system=digest_system
        self.color= color
        self.weight =weight

    def add_tail(self,len,wid,speed):
        self.tail= Tail(len,wid,speed)

class Tail:
    def __init__(self,len,wid,speed):
        self.len=len
        self.wid=wid
        self.speed=speed
class Cat(Animal):
    def __init__(self,legs,digest_system,color,weight,second_color):
        super().__init__(legs,digest_system,color,weight)
        self.second_color=second_color
        self.mustache_length=8
        self.eat_number = 0
    def hunt_mice(self):
        self.eat_number += 1
    def get_hunted_mice(self):
        return self.eat_number

tiger=Cat(23,"ghhf","blue",56,"black")
tiger.add_tail(3,5,8)
print(tiger)







