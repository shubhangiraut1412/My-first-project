class A():

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def set_a(self ,a):
        self.a = a

    def set_b(self, b):
        self.b = b

    def get_a(self):
        return self.a

    def get_b(self):
        return self.b


a1=A(10,20)
print(a1.a)
print(a1.b)
a1.set_a(300)
print(a1.get_a())


