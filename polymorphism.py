
#area of rectangle and circle
'''
class Rectangle:
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area(self):
        return self.l*self.b
class Circle:
    def __init__(self,r):
        self.r=r
    def area(self):
        return 2*3.14*self.r*self.r
R=Rectangle(2,3)
C=Circle(10)
a=R.area()
b=C.area()
x=[a,b]
for i in x:
    print(i)
'''
#Bike and Car
'''
class Bike:
    def __init__(self,model,wheels):
        self.model=model
        self.wheels=wheels
    def num_of_wheels(self):
        return f'Bike with model:{self.model} has wheels:{self.wheels}'
class Car:
    def __init__(self,model,wheels):
        self.model=model
        self.wheels=wheels
    def num_of_wheels(self):
        return f'Car with model:{self.model} has wheels:{self.wheels}'
b=Bike('TVS',2)
s=b.num_of_wheels()
print(s)
c=Car('TATA',4)
t=c.num_of_wheels()
print(t)
'''
#car and bus
'''
class Vehicle:
    def __init__(self,name,nofpsgers):
        self.name=name
        self.nofpsgers=nofpsgers
    def capacity(self):
        return f'name of the vehicle is:{self.name} and num of passengers:{self.nofpsgers}'
class Bus(Vehicle):
    def comfort(self):
        return f'{self.name} has less comfortable than other'
class Car(Vehicle):
     def comfort(self):
        return f'{self.name} has more comfortable than other'
b=Bus('bus',80)
B2=b.capacity()
B1=b.comfort()
#print(B1)
#print(B2)
c=Car('car',4)
C2=c.capacity()
C1=c.comfort()
#print(C1)
#print(C2)
    
x=[B2,B1,C2,C1]
for i in x:
    print(i)
'''
#ANIMAL
'''
class Animal:
    def __init__(self,name,food):
        self.name=name
        self.food=food
    def diet(self):
        return f'the {self.name} eats {self.food}'
class Carnivore(Animal):
    def type_of_animal(self):
        return f'the {self.name} is carnivore'
class Herbivore(Animal):
    def type_of_animal(self):
        return f'the {self.name} is herbivore'
class Tiger(Carnivore):
    def color(self):
        return f'tiger has yellow color'

class Cow(Herbivore):
    def color(self):
        return f'Cow has white color'
t=Tiger('Tiger','flesh')
T1=t.color()
T2=t.diet()
T3=t.type_of_animal()
c=Cow('cow','grass')
C1=c.color()
C2=c.diet()
C3=c.type_of_animal()
x=[C1,C2,C3,T1,T2,T3]
for i in x:
    print(i)
'''
#instruments
'''
class Instrument:
    def __init__(self,name,type1,make_sound,cost):
        self.name=name
        self.type1=type1
        self.make_sound=make_sound
        self.cost=cost
    def sound(self):
        return f'the instrument {self.name} is {self.type1} is making sound:{self.make_sound}'
class Guitar(Instrument):
    def get_cost(self):
        return f'the cost of Guitar is {self.cost}'

class Piano (Instrument):
    def get_cost(self):
        return f'the cost of Piano is {self.cost}'

class Drums(Instrument):
    def get_cost(self):
        return f'the cost of Drums is {self.cost}'

        
g1=Guitar('Guitar','non wooden','*****',1000)
G1=g1.sound()
G2=g1.get_cost()

p=Piano('Piano','wooden','#####',5000)
P1=p.sound()
P2=p.get_cost()


d=Drums('Guitar','wooden','$$$$$$',2000)
D1=d.sound()
D2=d.get_cost()

x=[G1,G2,P1,P2,D1,D2]
for i in x:
   print(i)
'''

    
        
    
    





































        
        
        
        
