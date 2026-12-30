import math
def Nhap():
    n=int(input('n='))
    return n

def KiemtraSNT(x):
    for i in range (2,int(math.sqrt(x))+1):
        if x%i==0:
            return False
        return True
    
def InSNT(n):
    dem=0
    x=2
    while dem<n:
         if KiemtraSNT(x):
               print(x,end=', ')
               dem+=1
         x+=1
n=Nhap()
InSNT(n)