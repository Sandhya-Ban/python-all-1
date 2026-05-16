#factorial of num
'''
def fact(n):
    if n==1:
        return 1
    else:
        return n*fact(n-1)
res=fact(5)
print(res)
'''
#nth fibonocii
'''
def feb(pos):
    if pos<=1:
        return pos
    else:
        return feb(pos-1)+feb(pos-2)
res=feb(6)
print(res)
'''
#sum of digits
'''
def sd(n):
    s=0
    if n<=9:
        return n
    else:
        t=n%10
        s=s+t
        return s+sd(n//10)
    
res=sd(3)
print(res)
'''
#sum until single digit
'''
def sd(n):
    s=0
    if n<=9:
        return n
    else:
        t=n%10
        s=s+t
        return s+sd(n//10)
    
res=sd(178)
if res>=9:
    x=sd(res)
    print(x)
else:
    print(res)
'''
#54321012345
'''
def dip(n):
    print(n,end='')
    if n==0:
        return
    dip(n-1)
    print(n,end='')
dip(5)
'''
#sum of elements
'''
def rec(x):
    if not x:
        return 0
    else:
        return x[0]+rec(x[1:])
x=[1,2,3,4,5]
print(rec(x))
'''
#reverse a string
'''
def rev(s):
    k=s[::-1]
    return k
s='hello'
print(rev(s))
'''
#reverse of list
'''

def rev(x):
    if len(x)<=1:
        return x
    else:
         return [x[-1]]+rev(x[:-1])
x=[8]
print(rev(x))
'''
#nested list into plane list
'''
y=[]
def flat(x):
    for i in x:
        if type(i)==list:
            flat(i)
        else:
            y.append(i)
    
x=[2,3,[9,0,8,[5,9,[[3,4,6,8]]]]]
flat(x)
print(y)
'''
#prime or not
'''
def prime(n,d=2):
    if n<=1:
        return False
    if d*d>n:
        return True
    if n%d==0:
        return False
    return prime(n,d+1)
    
res=prime(4)
if res==True:
    print('prime')
else:
    print('not prime')

'''
    
#lcd
'''
def lcd(n1,n2,d=2):
    if n1%d==0 and  n2%d==0:
        return d
    elif d<n1 or d<n2:
        return lcd(n1,n2,d+1)
    else:
        return False
res=lcd(25,100)
if res:
    print(res)
else:
    print('no lcd')

'''
#natural  numbers
'''
def natural(n,c=1):
    if n<=1:
        return 1
    
    if c<=n:
        print(c,end=' ')
        return natural(n,c+1)
    else:
        return 
    
        
natural(10)
'''
#odd
'''
def print_odds(n, c=1):
    if c <= n:
        odd = 2 * c-1
        print(odd, end=' ')
        return print_odds(n, c+1)  
print_odds(5)
'''
#palindrome or not
'''
def pl(s):
    if len(s)<=1:
        return True
    if s[0]!=s[-1]:
        return False
    else:
        return pl(s[1:-1])
res=pl('madam')
print(res)
'''
#Count the digits
'''
def count(n):
    if n<=9:
        return 1
    else:
        return 1+count(n//10)
res=count(12345)
print(res)
'''
#lenth of string
'''
def length(s):
    if s=='':
        return 0
    else:
        return 1+length(s[1:])
res=length('python lab')
print(res)
'''
#nth feb series
'''
def feb(n):
    if n<=1:
        return n
    return feb(n-1)+feb(n-2)

def fibrange(start,end):
    
    for i in range(0,end+1):
        f=feb(i)
        if f>end:
            break
        elif f>=start:
            print(f)

fibrange(1,10)
'''

            


    

    
        
        
        
    
        
    
    
    

































        
        


        































    
