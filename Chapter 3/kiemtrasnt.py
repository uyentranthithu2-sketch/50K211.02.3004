import math
n=int(input('n='))
kt=1 
for k in range(2,int(math.sqrt(n)+1),1):
    if n%k==0:
        kt=0
        break
if kt==1:
    print(f'{n} la SNT')
else:
    print(f'{n} khong la SNT')
