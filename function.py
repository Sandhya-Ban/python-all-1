#return a statemet
'''
def fun():
    c='hello'
    
    return c
res=fun()
print(res)
'''
#even or odd
'''
def fun():
    
    if n%2==0:
        print('even')

    else:
        print('odd')
n=int(input('eneter a num:'))
fun()
'''
#default argument
'''
def fun(a=1,b=6):
    c=a+b
    return c
res=fun(3,9)
print(res)
'''
#doc string
'''
def fun(n):
    hello welocme
    return n*2
res=fun(4)
print(fun.__doc__)
print(res)
'''
#prime or not
'''
def fun():
    cnt=0
    for d in range(2,(n//2)+1):
        if n%d==0:
            cnt=cnt+1
            d=d+1
    if cnt==0:
        print('prime')
    else:
        print('not prime')
n=int(input('enter a number:'))
fun()
'''
# 1 to 100 sum of prime
'''
def prime():
    s=0
    for n in range(1,101):
        cnt=0
        for d in range(2,(n//2)+1):
            if n%d==0:
                cnt=cnt+1
                d=d+1
        if cnt==0:
            s=s+n
    print(s)
prime()
'''
#strong
'''
def strong():
    for n in range(1,101):
        bkp=n
        s=0
        t=n%10
        f=1
        while t>1:
            f=f*t
            t=t-1
        s=s+f
        n=n//10
    if s==bkp:
       print(s)
strong()
'''
#1 to 1000 strong num
'''
def strong():
    for i in range(1,1001):
        bkp=i
        s=0
        temp=i
        while temp>0:
            t=temp%10
            f=1
            while t>1:
                f=f*t
                t=t-1
            s=s+f
            temp=temp//10
        if s==bkp:
            print(i)

strong()
'''
#min max
'''
def minmax():
    
    for i in range(0,len(x)):
        for j in range(0,len(x)-1):
            if x[i]<x[j]:
                x[i],x[j]=x[j],x[i]
    print(x)
    print('min=',x[0])
    print('max=',x[len(x)-1])
x=[1,3,2,0,9,8,7,6]
minmax()
'''
#sum of digits until single digit
'''
def fun(n):
    
    while True:
        s=0
        while n>0:
            t=n%10
            s=s+t
            n=n//10
        if n>9:
            n=s
        else:
            print(s)
            break
n=int(input('enter a number:'))
fun(n)
'''

#upper to lower
'''
s='RaMa'
k=''
for i in s:
    
    if i in 'abcdefghijklmnopqrstuvwxyz':
        ac=ord(i)
        if ac>=97 and ac<=123:
            k=k+chr(ac-32)
            
    elif i in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
        ac=ord(i)
        if ac>=65 and ac<=90:
            k=k+chr(ac+32)
        
print(k)
'''
#Perfect number
'''
def perfect(n):
    s=0
    for d in range(1,n):
        if n%d==0:
            s=s+d
    if s==n:
        return True
    else:
        return False
n=int(input('enter a number:'))
res=perfect(n)
print(res)
'''
#list of squares from 1 to 10
'''
def squares(a,b):
    x=[]
    for i in range(a,b+1):
        s=i**2
        x.append(s)
    print(x)
squares(1,10)
'''
#product of all numbers in a tuple
'''
def product(x):
    p=1
    for i in range(0,len(x)):
        p=p*x[i]
    print(p)
x=(1,2,3,4,5)
product(x)
'''
#perfect num
'''
def perfect(k):
    s=0
    for d in range(1,(x//2)+1):
        if x%d==0:
            s=s+d
    if s==x and  x!=0:
            print(x)
    
k=[9,4,5,28,99,45,1,0,6,100]
#perfect(9)
for x in k:
    perfect(k)
'''
#1.Given a list of numbers, use map() to return a new list containing the squares of only the even numbers. All odd numbers should remain unchanged.
#Input:
#numbers = [1, 2, 3, 4, 5, 6]
#Output:
#[1, 4, 3, 16, 5, 36]
'''
x = [1, 2, 3, 4, 5, 6]
res=map(lambda n:n**2 if n%2==0 else n,x )
print(list(res))
'''
#Given a list of strings, use map() to reverse each word in the list.
#Input:
#words = ['hello', 'world', 'python']
#Output:
#['olleh', 'dlrow', 'nohtyp']
'''
words = ['hello', 'world', 'python']
res=map(lambda i:i[::-1],words)
print(list(res))
'''
#Given a list of words, use map() to return a new list where each word starts with a capital letter.
#Input:
#words = ['python', 'is', 'awesome']
#Output:
#['Python', 'Is', 'Awesome']
'''
words = ['python', 'is', 'awesome']
res=map(lambda i:i.capitalize(),words)
print(list(res))
'''
#Given a list of strings, use map() to return a list containing the lengths of each string.
#Input:
#words = ['apple', 'banana', 'cherry']
#Output:
#[5, 6, 6]
'''
words = ['apple', 'banana', 'cherry']
res=map(lambda i:len(i),words)
print(list(res))
'''
#square of a num
'''
s=lambda x:x**2
res=s(8)
print(res)
'''
#adding of 2 num
'''
add=lambda a,b:a+b
res=add(12,45)
print(res)
'''
#max of 2 numbers
'''
maximum=lambda a,b:a if a>b else b
res=maximum(10,9)
print(res)
'''
#even or odd
'''
s=lambda n:'even' if n%2==0 else 'odd'
res=s(97643)
print(res)
'''
#extracting last character from a string
'''
s='Sandhya'
k=lambda i:i[len(s)-1]
res=k(s)
print(res)
'''
#[(5,7),(9,0),(4,6),(5,1)]
'''
x=[(5,7),(9,0),(4,6),(5,1)]
output=sorted(x,key=lambda i:i[1])
print(output)
'''
#filter to find even
'''
x=[3,5,8,9]
res=filter(lambda i:i%2==0,x)
print(list(res))
'''
#max of three numbers
'''
def maximum(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
res=maximum(10,34,34)
print(res)
'''
#sum all the numbers
'''
def summ(x):
    s=0
    for i in x:
        s=s+i
    return s
num=int(input('enter how many elements do you want:'))
x=[]
for i in range(1,num+1):
    c=int(input('enter the values:'))
    x.append(c)
print(x)
res=summ(x)
print(res)
'''
#count upper and lower cases in a given string by function
'''
def fun(s):
    cnt1=0
    cnt2=0
    for i in s:
        if i in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            cnt1=cnt1+1
        else:
            cnt2=cnt2+1
    return cnt1,cnt2
s=input('enter a string:')
res=fun(s)
print(res)
'''
#checking panagram or not
'''
def panagram(s):
    alp=set('abcdefghijklmnopqrstuvwxyz')
    k=set(s.lower())
    if alp.issubset(k):
        return True
    else:
        return False
s=input('eneter a string:')
res=panagram(s)
print(res)
    





        


    



    
    
        
            
        


        

        

















