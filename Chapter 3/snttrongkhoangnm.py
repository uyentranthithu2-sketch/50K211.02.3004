import math
n=int(input())
m=int(input())
if n<m and n>0 and m>0:
    for i in range(n,m+1):
        if i<2:
            continue
        for n in range (2,int(math.sqrt(i))+1):
            if i%n==0:
                break
        else:
            print(i,end=' ')