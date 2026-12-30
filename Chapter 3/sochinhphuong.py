import math
n=int(input())
for i in range (1,int(math.sqrt(n)+1)):
    socp=i*i
    if socp<=n:
        print(socp,end=' ')