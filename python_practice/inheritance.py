# # class Parent():
# #     name="parent name"
# #     address = "parent address"
# #     pincode = "parent pincode"
# #     dob = "parent dob"
# #     village = "parent village"
# #
# #     def __init__(self):
# #         print("Parent constructor")
# #
# #     def m1(self):
# #         print("parent m1")
# #
# #     def m2(self):
# #         print("parent m2")
# #
# #
# # class Child(Parent):
# #     name="child name"
# #     address = "child address"
# #     pincode = "child pincode"
# #
# #     def __init__(self, name):
# #         super().__init__()
# #         print("Child constructor")
# #         self.name = name
# #
# #     def m1(self):
# #         print("child m1")
# #
# #
# #
# # c1=Child("s")
# #
# # print(c1.name)
# # print(c1.address)
# # print(c1.pincode)
# # print(c1.dob)
# # print(c1.village)
# #
# # c1.m1()
# # c1.m2()
# #
#
# # class A():
# #     name="parent name"
# #     address="parent address"
# #     dob="parent dob"
# #     email="parent email"
# #
# #     def __init__(self,name):
# #         super().__init__(name)
# #         print("super constructor")
# #
# #     def m1(self,name):
# #         print(name)
# #
# #     def m2(self,):
#
#
#
#
# class Vehicle():
#     manufacturer = 'Maha'
#
#     def m1(self):
#         print(self.manufacturer)
#
#
# class Car(Vehicle):
#
#     def __init__(self,name, seat,color, no_plate):
#         self.name=name
#         self.seat=seat
#         self.color=color
#         self.no_plate=no_plate
#
#
# class Bike(Vehicle):
#     def __init__(self,name,color,no_plate):
#         self.name=name
#         self.color=color
#         self.no_plate=no_plate
#
#
#
# nexon_car=Car("Nexon", "4", "blue", "mh-27 b-2134")
# punch_car=Car("Punch", "5", "red", "mh-30 b-2134")
# fz_bike=Bike("fz","black","mh-32 c8590")
# spender_bike=Bike("spender","red","mh-327 c8590")
#
# print(nexon_car.name,nexon_car.seat,nexon_car.color, nexon_car.no_plate, nexon_car.manufacturer)
# print(punch_car.name,punch_car.seat,punch_car.color, punch_car.no_plate, punch_car.manufacturer)
# print(fz_bike.name,fz_bike.color,fz_bike.no_plate, fz_bike.manufacturer)
# print(spender_bike.name,spender_bike.color,spender_bike.no_plate, spender_bike.manufacturer)
#
#
#
# #
# class A():
#     pass
#
# class B():
#     pass
#
# class C():
#     pass
#
# class AA(A, B):
#     pass
#
# class AAA(AA, C):
#     pass
#
#
#
#
class Base:
    def __init__(self,value):
        self.value=value
class Derived(Base):
    def __init__(self,value,extra):
        super.extra=extra

obj=Derived(10,"extra_data")
print(obj.extra)






