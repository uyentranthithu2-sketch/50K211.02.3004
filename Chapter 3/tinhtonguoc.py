n=int(input())
tong=1+n
i=2
while i<=n//2:
    if n%i==0: tong=tong+i
    i=i+1
print(tong)