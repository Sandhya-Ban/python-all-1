

#right angle triangle
'''
rows=int(input("enter number of rows:"))
i=1
while i<=rows:
    print(i*'*')
    i=i+1
'''
#left angle triangle
'''rows=int(input("enter no. of rows:"))
i=1
space=' '
star='*'
while i<=rows:
    print(space*(rows-i),star*i)
    i=i+1
'''


#equilateral triangle
'''
rows=int(input("enter no.of rows:"))
i=1
space=' '
star='*'
while i<=rows:
    print(space*(rows-i),star*(2*i-1))
    i=i+1
'''
#numbers
'''
n=5
i=1
while i<=n:
    j=1
    while j<=i:
        print(j,end="")
        j=j+1
    print()
    i=i+1
'''
#numbers reverse
'''n=int(input("enter  no of rows:"))
i=1
space=' '
while i<=n:
    print(space*(n-i),end='')
    j=i
    while j>=1:
       print(j,end="")
       j=j-1
    print()
    i=i+1
'''
#decreasing of right angle triangle
'''
rows=int(input("enter no . of rows:"))
i=0
star='*'
while i<=rows:
    print(star*(rows-i))
    i=i+1
'''
#decreasing of left angle triangle
'''
rows=int(input("enter no. of rows:"))
space=' '
star='*'
i=1
while i<=rows:
    print(space*(i-1),star*(rows-i))
    i=i+1
'''
#up-down equilateral triangle
'''
rows=int(input("enter no. of rows:"))
space=' '
star='*'
i=1
while i<=rows:
    print(space*(i-1),star*(2*(rows)-2*i+1))
    i=i+1
'''
#empty triangle
'''
rows=int(input("enter no of rows:"))
star='*'
space=' '
i=1
while i<=rows:
    if i==1 or i==5:
        print(star*i,space*(i+1))
    else:
        print(star*1,space*(i-1),star*1)
    i=i+1
'''

#square
'''
rows=int(input("enter no of rows:"))
star=" *"
space="  "
i=1
while i<=rows:
    if i==1 or i==rows:
        print(space*0,star*rows)
    else:
        print(star*1,space*(rows-2),star*1)
    i=i+1
'''
#number patterns
'''
n=int(input("enter no. of rows:"))
i=1
while i<=n:
    print(str(i)*i)
    i=i+1
'''
#number patterns 2
n=int(input("enter no. of rows:"))#5
i=1
space=' '
while i<=n:#1<=5
    print(space*(n-i),end='')#3s 1
    j=i
    while j>=1:#1<=1
        print(j,end='')#1
        j=j-1
    print()
    i=i+1















    
