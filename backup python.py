#1  to 10
'''
for i in range(1,11):
    print(i)
'''
#1 to n
'''
n=int(input('enetr a number:'))
for i in range(1,n+1):
    print(i)
'''
#first 10 whole
'''
i=1
while i<=10:
    print(i,'-->',i**2)
    i=i+1
'''
#series 105,98,.....7
'''
n=105
diff=7
while n>7:
    n=n-diff
    print(n)
'''
#first 100 in reverse order
'''
n=100
while n>=1:
    print(n)
    n=n-1
'''
#sum of first 25 even numbers
'''
i=1
sum=0
while i<=50:
    if i%2==0:
        sum=sum+i
    i=i+1
print(sum)
'''

#table
'''
n=int(input('enter a number:'))
for i in range(1,11):
    print(n,'*',i,'=',i*n);
'''
#prime or not
'''
n=int(input('enter a number:'))
cnt=0
d=1
while d<=n:
        if n%d==0:
            cnt=cnt+1
        d=d+1 
if cnt==2:
        print('prime')
        
else:
        print('not prime')
'''
#first 10 prime numbers
'''
prime_cnt=10
n=2
cnt=0
while cnt<prime_cnt:
    for i in range(2,(n//2)+1):
        if n%i==0:
            break
    else:
            print(n)
            cnt=cnt+1
    n=n+1

'''
#decorator
'''
x=[10,0,8,9,6,4,12]
def decfun(fun):
    def inner(z):
        l=sorted(z)
        fun(l)
    return inner
@decfun
def display(y):
    print(y)
display(x)
print(x)
'''
#prime
'''
def decfun(fun):#decfun(display(n))
    def prime(n):
        for i in range(2,(n//2)+1):
            if n%i==0:
                return False
            else:
                return True
    return prime
@decfun
def display(n):
    return n
n=int(input('enter a num:'))
res=display(n)
print(res)
'''
#convert lower to upper
'''
def decfun(fun):
    def wrapper(s):
        x=''
        for i in s:
            x=x+i.upper()
        return x
    return wrapper
@decfun
def display(s):
    return s
s=input('enter a string:')
res=display(s)
print(res)

'''
#vowels in small consonents in capital
'''
def decfun(fun):
    def wrapper(s):
        x=''
        for i in s:
            if i in 'aeiouAEIOU':
                x=x+i
            else:
                x=x+i.upper()
        return x
            
    return wrapper
@decfun
def display(s):
    return s
s='Sandhya'
res=display(s)
print(res)
'''
                
#opps
#even prime
'''
class Evenprime:
    def __init__(self,n):
        self.n=n
    def xyz(self):
        for i in range(2,(self.n//2)+1):
            if self.n%i==0:
                return False
        else:
            return self.n
    def abc(self):
        if self.xyz():
            if self.n%2==0:
                return True
            else:
                return False
        return False
        
n=int(input('eneter a number:'))
obj=Evenprime(n)
res=obj.abc()
print(res)
'''

#first non repeating
'''
x=[4,5,4,6,7,6,8]
y=[]
for i in range(0,len(x)):
    if x.count(x[i])==1:
        y.append(x[i])
print(y)
for i in range(0,len(y)+1):
    print(y[0])
    break
'''   
#
'''
s='this is test string'
x=''
for i in range(0,len(s)+1):
    if s[i]==s[0]:
        x=x+s[i].upper()
    elif x[i]==' ':
        x=x+s[(i+1)].upper()
    else:
        x=x+s[i].lower()
print(x)

'''
#
'''
s = 'this is test string'
x = ''
for i in range(len(s)):
    if i==0 or s[i-1]==' ':
        x=x+s[i].upper()
    else:
        x=x+s[i]
print(x)
    
'''
#Find the Sum of the given number by using recursive Function 
#Input:12345 
#Output:15
'''
def fun(n):
    if n==0:
        return 0
    else:
        return n%10+fun(n//10)
n=12345
res=fun(n)
print(res)
'''
#Convert the nested list into single list by using recursive function
'''
L= [1, [2,3],4,[5], [6,7,8,9],10]
x=[]
def flattern(L):
    for i in L:
        if type(i)==list:
            flattern(i)
        else:
            x.append(i)
    return x

            
res=flattern(L)
print(res)
'''
#nth even numbers
'''

cnt=0
n=5
i=0
while cnt<n:
    if i%2==0:
        print(i)
        cnt=cnt+1
    i=i+1
'''
#three chsracters
'''
s='sandhy'
x=''
for i in range(len(s)+1):
    if i==0 or i==len(s)//2 or i==len(s)-1:
        x=x+s[i]
print(x)
'''
#middle three characters
'''
s='jhondipPeta'
x=''
for i in range(0,len(s)):
    if i==len(s)//2:
        x=x+s[i-1]+s[i]+s[i+1]
print(x)

'''
#append new string in the middle of old string
'''
s='sandhya'
y='yashwanth'
mid=len(s)//2
s=s[:mid]+y+s[mid:]
print(s)

'''

#first mid klast cahracters from each string
'''
s='sandhya'
y='yashwanth'
k=''
mid1=len(s)//2
mid2=len(y)//2
k=s[0]+y[0]+s[mid1]+y[mid2]+s[len(s)-1]+y[len(y)-1]
print(k)
'''
#aarange the string that lower will come first
'''
s='SanDHyaA'
x=''
for i in s:
    if i in 'abcdifghijklmnopqrstuvwxyz':
        x=x+i
for i in s:
    if i not in 'abcdefghijklmnopqrstuvwxyz':
        x=x+i
print(x)

'''

#or 
'''
s='YasHWanTh'
upper=[]
lower=[]
x=''
for i in s:
    if i.islower():
        lower.append(i)
    else:
        upper.append(i)
x=''.join(lower+upper)
print(x)
'''
#count each char of each type
'''
s= "P@#yn26at^&i5ve"
cnt1=0
cnt2=0
cnt3=0
for i in s:
    if i.isalpha():
        cnt1=cnt1+1
    elif i.isdigit():
        cnt2=cnt2+1
    else:
        cnt3=cnt3+1
print('characters=',cnt1)
print('num=',cnt2)
print('special=',cnt3)
'''
#shuffle two string
'''
import random
s1='abcd'
s2='xyz'
x1=list(s1)
x2=list(s2)
random.shuffle(x1)
random.shuffle(x2)
res=''.join(x1+x2)

print(res)
'''
#replace spaces with character
'''
s='m d m'
x=''
ch='a'
for i in s:
    if i==' ':
        x=x+ch
    else:
        x=x+i
print(x)
'''
#subset
'''
s1='sowsowsow'
s2='sowmya'
x1=set(s1)
x2=set(s2)
print(x1)
print(x2)
res=x1.issubset(x2)
print(res)
'''
#occurances of substrings
'''
s= "Welcome to USA. usa awesome, isn't it?"
start=0
words=[]
for i in range(0,len(s)):
    if i==' ':
        w=s[start:i]
        words.append(w)
        start=i+1
        words.append(s[start:])
        print(words)
        al=[]
        for w in words:
            if w not in al:
                cnt=words.count(w)
                print(w,'-->',cnt)
                al.append(w)
            print(al)
'''
#sum of digits until single didgit
'''
n=12345
s=0
while True:
    while n>0:
        t=n%10
        s=s+t
        n=n//10
    if n>9:
            n=s
    else:
             print(s)
             break
'''
#digit count
'''
n=123
cnt=0
while n>0:
    n=n//10
    cnt=cnt+1
'''

#maximum without max
'''
x=[4,5,9,2,19,7]
m=x[0]
for i in x:
    if i>m:
        m=i
print(m)
'''
#replace non vowels with *
'''
s='apple'
x=''
for i in s:
    if i not in 'aeiouAEIOU':
        x=x+'*'
    else:
        x=x+i
print(x)
'''
#
'''
x=['1','2','3','4']
y=[]
for i in x:
    y=y+[int(i)]
print(y)
    
'''
#remove duplicate
'''
def dup(s):
    x=''
    for i in s:
        if i  not in x:
            x=x+i
    return x
s='sandhya'
res=dup(s)
print(res)

'''
'''
def isstring(v):
     output=[]
     for i in v:
         if i not in output:
             output.append(i)
     return output
res=isstring('sirisha')
print(res)
k=''.join(res)
print(k)

'''
#longest word in a sentence
'''
s=input('enter a string')
x=s.split()
print(x)
mx=''
for i in x:
    if len(i)>len(mx):
        mx=i
    elif len(i)==len(mx):
        mx=mx+' ,'+i
print(mx)
'''
#first non repeated character
'''
s=input('enter a string:')
x=''
for i in s:
    if s.count(i)==1:
        x=x+i
        
        
print(x)
print(x[0])
'''
#count the occurances of specific substring
'''
s=input('enter a string:')
i=input('enter a substring:')
if i in s:
    x=s.split()
    print(x)
    for i in x:
        c=x.count(i)
        print(i,'-->',c)
        break
else:
    print('not available')

'''
#counting the sub str
'''
x='abcabcab'
y='ab'



c=x.count(y)
print(c)

'''

#Sample String : 'w3resource'
#Expected Result : 'w3ce'
#Sample String : 'w3'
#Expected Result : 'w3w3'
#Sample String : 'w'
#Expected Result : Empty String
'''

s='w3'
x=''
if len(s)>2:
    for i in range(0,len(s)):
        x=x+s[0]+s[1]+s[len(s)-2]+s[len(s)-1]    

        print(x)
        break
else:
    print('not found')
'''

#factorial of a given number using dec
'''
def decfun(fun):
    def wrapper(n):
        if n==0 or n==1:
            return n
        elif n>=2:
            f=1
            for i in range(2,n+1):
                f=f*i
            return f
    return wrapper
                
                
                               
@decfun
def main(n):
    return n
n=int(input('enter a number:'))
res=main(n)
print(res)
    
'''

#even numbers using decorator
'''
def decfun(fun):
    def inner(n):
        if n%2==0 or n==0:
            return True
        else:
            return False
    return inner
@decfun
def main(n):
    return n
n=30
res=main(n)
print(res)
'''    
#1 to 100 even numbers
'''
def decfun(fun):
    def even(n1,n2):
        x=[]
        for i in range(n1,n2+1):
            if i%2==0:
                x.append(i)
        return x
    return even
        
@decfun
def main(start,end):
           return start,end
start=1
end=20
res=main(start,end)
for i in res:
    print(i)
'''
#Create a Python set such that it shows the element from both lists in a pair
'''
x = [2,3,4,5,6,7,8]
y= [4,9,16,25,36,49,64]
s=set()
for i in range(0,len(x)):
   
        s.add((x[i],y[i]))
print(s)
'''
#split the string
'''
l='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
n=int(input('enter a num:'))
start=0
end=n
for i in range(start,len(l)):
        print(l[start:end])
        start=end
        end=end+n

'''
# first non repeated
'''
s='aaabcc'
x=''
for i in s:
    if s.count(i)==1:
        x=x+i
print(x[0])
'''
#
'''
s='the quick brown fox'
x=s.split()
print(x)
y=''
for i in x:
    y=i+' '+y
print(y)
'''    
'''
#sum of digits until 1 digit
def fun(n):
    if n<=9:
        return n
    else:
        s=n%10+fun(n//10)
        if s<=9:
            return s
        else:
            n=s
            return fun(n)
n=789
res=fun(n)
print(res)
'''
#max and min in list
'''
x=[7,88,3,4,2,9,4,5,78]
for i in range(0,len(x)):
    for j in range(i+1,len(x)):
        if x[i]>x[j]:
            x[i],x[j]=x[j],x[i]
print(x)
print('max=',x[len(x)-1])
print('min=',x[0])
'''

'''
x=[1,4,5,6,3,1,5,9,0]
y=[]
z=[]
for i in x:
    if x.count(i)==1:
        y.append(i)
    else:
        z.append(i)
    continue
    
print(y)
print(z)
'''
#Given two lists, l1 and l2, write a program to create a third list l3 by picking an odd-index element from the list l1 and even index elements from the list l2.

#Given:

'''
l1 = [3, 6, 9, 12, 15, 18, 21]#odd
l2 = [4, 8, 12, 16, 20, 24, 28]#even
l3=[]
for i in range(0,len(l1)):
    if i%2==1:
        l3.append(l1[i])
for j in range(0,len(l2)):
    if j%2==0:
        l3.append(l2[j])
print(l3)

'''
#Create a Person class with attributes like name, age, and gender, and a method greet() that prints a greeting.
'''
class Person:
    def __init__(self,name,age,gender):
        self.age=age
        self.name=name
        self.gender=gender
    def greet(self):
        print('Hello')
obj=Person('raju',21,'Male')
obj.greet()
'''

#splitting list
'''
def chunk(x,size):
    for  i in range(0,len(x),size):
        yield x[i:i+size]
        
    
x=[11,45,8,23,14,12,78,45,89]
size=3
res=chunk(x,size)
y=list(res)
print(y)
for j in y:
   j.reverse()
   print(j)

'''
#count occurance of each element
'''
x= [11, 45, 8, 11, 23, 45, 23, 45, 89]
d={}
for k in x:
    cnt=x.count(k)
    d[k]=cnt
print(d)
    
'''    


































