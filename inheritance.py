class Animal():
    def spea(self):
        print("Barks")

class dog(Animal):
   def speaks(self):
       print("Suee")
   a=23

animal_type=dog()
# animal_type.spea()
animal_type.speaks()

class Car:
    def __init__(self, brand, speed):
        self.__brand = brand
        self.__speed = speed

    def brand_info(self):
        return self.__brand, self.__speed

    def accelerate(self, increment):
        if increment > 0:
            self.__speed += increment


car1 = Car('Audi', 120)

print(car1.brand_info())   # calling the method

car1.accelerate(20)
print(car1.brand_info())
