n=int(input())
m=int(input())
tong=0
for i in range (n,m+1):
    if i%10==0:
        tong=tong+i
        print(tong)

