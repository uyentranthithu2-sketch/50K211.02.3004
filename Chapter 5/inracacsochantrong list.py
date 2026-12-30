#Nhập n số nguyên
#In ra TBC các số nguyên chẵn trong list
def Nhap():
    n=int(input('n='))
    L=[]
    for i in range(n):
        so=int(input())
        L.append(so)
    return L
def TimsoChan(L):
    tong=0
    dem=0
    for i in range(len(L)):
        if L[i]%2==0:
            tong=tong+L[i]
            dem=dem+1
    return tong,dem
def TBC(tong,dem):
    if dem>0:
        print('TBC=',tong/dem)
    else:
        print('TBC=0')
L=Nhap()
tong,dem=TimsoChan(L)
TBC(tong,dem)
    