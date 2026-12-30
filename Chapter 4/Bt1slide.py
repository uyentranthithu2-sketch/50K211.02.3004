import math
def Nhap():
    n=int(input('n='))
    return n
def KiemtraSNT(n):
    ktra=1
    for i in range (2,int(math.sqrt(n))+1,1):             
        if n%i==0:
            ktra=0
            break
    if ktra==1:
        print(f'{n} la SNT')
    else:
        print(f'{n} khong la SNT')
def InKQ():
    print()
n=Nhap()
KiemtraSNT(n)
InKQ()