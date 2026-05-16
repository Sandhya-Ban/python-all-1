#factorial of num
'''
def decfun(fun):
    return fun
@decfun   
def fact(n):
    f=1
    s=0
    while n>0:
        f=f*n
        n=n-1
    print(f)
n=int(input('enter a number:'))
fact(n)
'''
#sum of 1 to 100 eevn num

'''
def decfun(fun):
    return fun
   
@decfun
def suma():
    s=0
    for i in range(1,101):
        if i%2==0:
            s=s+i
    print(s)
suma()
'''

#prime or not
'''
def decfun(fun):
    return fun
@decfun
def prime(n):
    cnt=0
    for d in range (1,n+1):
        if n%d==0:
            cnt=cnt+1
    if cnt==2:
        print('prime')
    else:
        print('notprime')
n=int(input('enter a num:'))
prime(n)
'''
#max num is even or not
#x=[3,9,0,8,6,4,2,10,907]
'''
def decfun(fun):
    return fun
@decfun
def even(x):
    for i in range(0,len(x)):
        for j in range(0,len(x)-1):
            if x[i]<x[j]:
                x[i],x[j]=x[j],x[i]
    print(x)
    if x[len(x)-1]%2==0:
        print('even')
    else:
        print('odd')
                
                      
x=[3,9,0,8,6,4,2,10]
even(x)
'''
#
    
    






















































        
   
