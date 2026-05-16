#area and perimeter of rectangle
'''
class Rectangle:
    def __init__(self,l,b):
        self.length=l
        self.breadth=b
    def area(self):
        print(self.length*self.breadth)
    def perimeter(self):
        print(2*(self.length+self.breadth))
obj1=Rectangle(10,20)
obj2=Rectangle(4,5)
obj1.area()
obj2.perimeter()
'''
#person information
'''
class Person:
    def __init__(self,n,a):
        self.name=n
        self.age=a
    def info(self):
        print(self.name,self.age)
n1=Person('sandhya',21)
n1.info()
n2=Person('sowmya',21)
n2.info()
'''
#arithmatic operations
'''
class Arithmetic:
    def __init__(self,a,b):
         self.a=a
         self.b=b

    def addition(self):
        print(self.a+self.b)
    def sub(self):
        print(self.a-self.b)
    def mul(self):
        print(self.a*self.b)
    def div(self):
        print(self.a/self.b)
a=int(input('enter a value:'))
b=int(input('enter b value:'))
res=Arithmetic(a,b)
res.addition()
res.sub()
res.mul()
res.div()
'''
#cirle area,circumference
'''
class Circle:
    def __init__(self,r):
        self.r=r
    def area(self):
        print(3.14*self.r*self.r)
    def cir(self):
        print(2*3.14*self.r)
r=int(input('enter radius:'))
res=Circle(r)
res.area()
res.cir()
'''
#create student details
'''
class Student:
    def __init__(self,n,r,m1,m2,m3):
        self.n=n
        self.r=r
        self.m1=m1
        self.m2=m2
        self.m3=m3
    def info(self):
        print(self.n,self.r)
    def avg(self):
        print((self.m1+self.m2+self.m3)//3)
res=Student('h',8,2,3,5)
res.avg()
res.info()
'''
#creating object automatically it for only huge data
'''
class Student:
    def __init__(self,n,a,r):
        self.n=n
        self.a=a
        self.r=r

    def info(self):
        print(self.n,self.a)
    @classmethod
    def Createobj(cls,data):
        n,a,r=data.split('|')
        obj=cls(n,int(a),int(r))
        return obj
x=[
    'raju|56|78',
    'Rani|34|67'
    ]

L=[]
for i in x:
    s=Student.Createobj(i)
    L.append(s)
    
for k in L:
    k.info()
'''
#Bank Transaction
'''
class Bank:
    
    def __init__(self,a,b,bal=0):
        self.a=a
        self.b=b
        self.bal=bal
    def deposit(self):
          self.bal=self.bal+self.a
          print('total balance after deposit=',self.bal)
    def withdraw(self):
        if self.b>self.bal:
            print('insufficient balance')
        else:
            
            self.bal=self.bal-self.b
            print('total balance after withdraw=',self.bal)
    def getbalance(self):
        print('current balance is:',self.bal)
    
        
a=int(input('enter deposite amount:'))
b=int(input('enter withdraw amount:'))

res=Bank(a,b)
res.deposit()
res.withdraw()
res.getbalance()
'''
#prime or not
'''
class Prime:
    def __init__(self,n):
        self.n=n
    def digit(self):
        cnt=0
        for d in range(1,self.n+1):
            if self.n%d==0:
                cnt=cnt+1
        return cnt
    def primeornot(self):
        s=self.digit()
        if s==2:
            print('prime')
        else:
            print('not prime')
obj=Prime(9)
obj.primeornot()
'''
#strong or not
'''
class Strong:
    def __init__(self,n):
        self.n=n
        
    def fact(self):
        s=0
        bkp=self.n
        temp=self.n
        while temp>0:
            t=temp%10
            f=1
            while t>1:
                f=f*t
                t=t-1
            s=s+f
            temp=temp//10
        return s,bkp
    def final(self):
        k,bkp=self.fact()
        if k==bkp:
            print('strong')
        else:
            print('no')
obj=Strong(1)
obj.final()
'''
#sum of digits even or odd
'''
class Even:
    def __init__(self,n):
        self.n=n
    def evenornot(self):
        temp=self.n
        s=0
        while temp>0:
            t=temp%10
            s=s+t
            temp=temp//10
        return s
    def final(self):
        k=self.evenornot()
        if k%2==0:
            print('even')
        else:
            print('odd')


n=int(input('enter a num:'))
obj=Even(n)
obj.final()
'''
#vowelcount
'''
class Vowel:
    def __init__(self,s):
        self.s=s
    def v(self):
        cnt=0
        for i in self.s:
            if i in 'aeiouAEIOU':
                cnt=cnt+1
        return cnt
        

s=input('enter a string:')
obj=Vowel(s)
k=obj.v()
print(k)
'''
#


        
                
    
    




    

        






































