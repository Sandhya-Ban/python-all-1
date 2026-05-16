#number patterns
'''
n=int(input("enter no. of rows:"))
i=n
while i>=1:
    print(str(i)*i)
    i=i-1
'''
n=int(input("enter no.of rows:"))
i=1
while i<=n:
    j=i
    while j>=1:
        print(j,end='')
        j=j-1
    print()
    i=i+1
