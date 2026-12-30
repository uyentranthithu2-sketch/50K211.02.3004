n=int(input(" "))
f=[0]*n # Khởi tạo list f có n phần tử 0
f[0]=0
f[1]=1
for i in range (2,n):
    f[i]=f[i-1]+f[i-2]
for i in range (0,n):
    print(f[i],end=" ")

#hoac
n=int(input())
a=0
b=1
for i in range (n):
    print(a,end=" ")
    c=a+b
    a=b
    b=c