import math 
n=int(input('n='))
kt=1
for i in range(2,math.isqrt(n)+1,1):
    if n%i==0:
        kt=0
        break
if kt==1:
    print(f'{n} la SNT')
else:
    print(f'{n} khong la SNT') 
   