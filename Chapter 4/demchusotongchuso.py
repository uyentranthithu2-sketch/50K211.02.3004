def Nhap():
    n=int(input())
    return n

def DemChuSo(n):
    dem=0
    while n>0:
        m=n%10
        dem=dem+1
        n=n//10
    return dem

def TongChuSo(n):
    s=0
    while n>0:
        k=n%10
        s=s+k
        n=n//10
    return s

def InKQ(n):
    print(DemChuSo(n))
    print(TongChuSo(n))

n=Nhap()
InKQ(n)