from abc import abstractmethod, ABC


class Vehicle(ABC):

    @abstractmethod
    def move(self):
        pass

    def m1(self):
        pass


class Car(Vehicle):

    def move(self):
        print('Car is now moved')

c=Car()
c.move()
