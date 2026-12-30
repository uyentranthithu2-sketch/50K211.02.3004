def Nhap():
    n=int(input())
    return n

def LaPalindrome(n):
    sodau=n
    i=0
    while n>0:
        socuoi=n%10
        i=i*10+socuoi
        n=n//10
    if sodau==i:
        return True
    else:
        return False 
        
def TongChuSo(n):
    s=0
    while n>0:
        k=n%10
        s=s+k
        n=n//10
    return s

def InKQ(n):
    if LaPalindrome(n)==True:
        print('La so nguyen to')
    else:
        print('Khong phai la so nguyen to')
    print(TongChuSo(n))

n=Nhap()
InKQ(n)
    
        
        
        
    
        
        
        
    
    