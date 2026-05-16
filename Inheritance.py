
#Animal
'''
class Animal:
    def __init__(self,meaoww,bowbow):
        self.meaoww=meaoww
        self.bowbow=bowbow
class Cat(Animal):
    def catsound(self):
        print('cat sound is:',self.meaoww)
class Dog(Animal):
    def dogsound(self):
        print('dog sound is:',self.bowbow)
c=Cat('meaoww','bowbow')
c.catsound()
d=Dog('meaoww','bowbow')
d.dogsound()
'''
#vehicle
'''
class Vehicle:
    def __init__(self,model,brand):
        self.model=model
        self.brand=brand
    def type_of_vehicle(self):
        return "this is a vehicle"
class Bike(Vehicle):
    def type_of_vehicle(self):
        
        
        return f"This is a bike model:{self.model} brand:{self.brand}"
class Car(Vehicle):
    def type_of_vehicle(self):
       
        return f"This is a car model:{self.model} brand:{self.brand}"
b=Bike('splender','23')
k=b.type_of_vehicle()
print(k)
c=Car('TOYOTA','99')
k=c.type_of_vehicle()
print(k)
'''
#fruits
class Fruit:
    def __init__(self,taste):
        self.taste=taste
class Apple:
    def __init__(self,taste,color,shape):
        super().__init__(taste)
        self.color=color
        self.shape=shape
    def appletaste(self):
        return f'apple taste is :{self.taste} color is :{self.color} and shape is :{self.shape}'

class Orange:
    def __init__(self,taste,color,shape):
        super().__init__(taste,color,shape)
        
    def appletaste(self):
        return f'apple taste is :{self.taste} and color is {self.color}and shape is :{self.shape}'
a=Apple('sweet','red','round')
k=a.appletaste()
print(k)


































        
