n=int(input())
a=0
b=1
if n>0:
    print(a,end=' ')
for i in range(1,n):
     print(b,end=' ')
     kq=a+b
     a=b
     b=kq