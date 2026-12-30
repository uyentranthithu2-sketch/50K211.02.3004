# Viết chương trình nhập 2 số nguyên dương n và m( n<=m), 
# in lên màn hình các số chính phương nằm trong đoạn từ n đến m
def Nhap():
    n=int(input('n='))
    m=int(input('m='))
    if n>0 and m>0 and (n<=m):
        return n,m
    
import math
def SoChinhPhuong(k):
    can_bac_hai = math.sqrt(k)
    return int(can_bac_hai) ** 2 == k

def InKQ(n,m):
       for i in range(n,m+1):
           if SoChinhPhuong(i):
              print(i,end=' ')
              
n,m=Nhap()   #NOTE: đầu cái này thì cuối cái kia
InKQ(n,m)
