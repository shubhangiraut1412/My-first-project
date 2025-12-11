# # # create class
# # # create variables
# # #create function with no arguments
# # #call function
# # import sys
# #
# # #
# # # class  A:
# # #
# # #     name = "Abhay"
# # #     age= 18
# # #     dob = "14.12.1999"
# # #     salary=40000
# # #     id =12108
# # #
# # #     def m1(self):
# # #         print("m1 execute")
# # #         print(self.name, self.age)
# # #     def m2(self):
# # #         print("m2 execute")
# # #         print(self.dob ,self.salary ,self.id)
# # #
# # # a = A()
# # # a.m1()
# # # a.m2()
# #
# # a=None
# # b=True
# # c=1236
# # d=12.18
# # e="shubh"
# #
# # print( a, type(a))
# # print( b, type(b))
# # print( c, type(c))
# # print( d, type(d))
# # print( e, type(e))
# #
# # aa = str(a)
# # bb=str(b)
# # cc= int(b)
# # print(aa, type(aa))
# # print(bb, type(bb))
# # print(cc, type(cc))
# # dd=int(c)
# # print(dd, type(dd))
# #
# # li=[1,2,3,4]
# # print((sys.getsizeof(li)))
# #
# #
# #
# #
# from traceback import print_tb
#
# # a= "shubhangi"
# # b=12
# # c=123
# # print(a, type(a))
# # print(b, type(b))
# # print(c, type(c))
# #
# # list1=[12,12,13,12,24]
# # print()
# # list1.append(1)
# #
# # list1.insert(12,2)
# # # print("insert =", list1)
# #
# # a=12221
# # b=None
# # c=False
# # d=12.11
# #
# # print(a,type(a))
# # print(b,type(b))
# # print(c,type(c))
# # print(d,type(d))
# #
# # list1=[12,12,1,2,12,12]
# # list2=[121,12,12,12,1,212]
# # print(list1, list2)
# #
# # list1=[12,11,13,13,12,98,99]
# # tuple1=(24,12,99,23,23,12)
# # set1={1,12,123,12}
# # print("previous",tuple1, "convert tuple to list=",list(tuple1))
# # print("convert set to list",list(set1))
# #
# # print("convert list to tuple", tuple(list1))
# # print("convert set to tuple", tuple(set1))
# #
# # print("convert list to set",set(list1))
# # print("convert tuple  to set",set(tuple1))
#
#
# class Person:
#     def __init__(self, age):
#         self.age = age
#
#     def get_age(self):
#         print(self.age)
#
# p1=Person(10)
# p2=Person(20)
#
# p1.get_age()
# p2.get_age()
#
#parameterised method
# def m1(age=18, name="john"):
#     print(f'Hello {name}, your age is {age}')
#
# #non parameterised method
# def m2():
#     print('Hello world m2')
#
#
# print(m1(12, "Advaith"))
# def m3(salary, id, passward ):
#     print(f'Hello {id}, your salary is {salary}, your password is {passward}')
#
# print(m3(20000,"advaith",1231221))
#
#
# def add_numbers(a=None, b=None):
#     if a is None:
#         return "ENTER FIRST NUMBER"
#     if b is None:
#         return "ENTER SECOND NUMBER"
#
#     return a + b
#
# print(add_numbers(70))

# def swap(a,b):
#     temp=None
#     temp=a
#     a=b
#     b=temp
#     return a, b
#
# print(swap(1, 2))

# def swap(a,b):
#     a=a+b
#     b=a-b
#     a=a-b
#     return a,b
# print(swap(10,20))

# for s in "shubhangi":
#   print(s)
#
# def odd_even(number):
#     if number % 2==0:
#         return "number is even"
#     else:
#         return "number is odd"


# n=int(input("Enter a number \n"))
#
# s=odd_even(n)
# print(s)

# name = "S-H-U-B-H"
#
# print(name.split('-'))
#
# #list1= list(map(int , input("enter numbers").split()))
#
# list1 = list(map(int, input("enter numbers\n").split()))
# for i in list1:
#     print(i)
#     print(odd_even(i))

# name="Shubhangi"
# print(name[0:6:2])
# print(name[:1])
# print(name[::-1])
# print(name[-4:-6:-1])
#
# for i in range(len(name)):
#     print(i, name[i:i+2:1])
#
#
# def check_even_odd(number):
#   if number % 2==0:
#       return "number is even"
#   else:
#       return "number is odd"
#
#
# n=int(input("Enetr the value \n"))
# s=check_even_odd(n)
# print(s)

# name="vedant"
# print(name[1:2:3])
# print(name[:3:])
# print(name[3:])
# print(name[-4::-1])
# print(name[::-1])
#
# def check_even_odd(number):
#     if number %2==0:
#         return "number is even"
#     else:
#         return "number is odd"
# n=int(input("enter a number\n"))
# s=check_even_odd(n)
# print(s)


# class Person():
#     def m1(self,a):
#         print("m1",a)
#
#     def m2(self,b):
#         print("m2",b)
#
#     def m3(self,c):
#         print("m3",c)
# a=Person()
# a.m1(21)
# a.m2(23)
# a.m3(34)

# print("welcome")
# for x in range(3):
#     print("x")
# print("Good morning college")

# def hello():
#     print("Good morning")
#     print("mrcet")
# print("hii")
# print("hello")
# hello()
# print("done!")
#
#


