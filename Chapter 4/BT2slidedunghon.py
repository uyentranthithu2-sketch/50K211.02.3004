import math 
def nhap():
    n=int(input('n='))
    return n

def LaSNT(x):
    for k in range(2,int(math.sqrt(x))+1):
        if x%k==0:
            return False
    return True

def INSNT(n):
    dem=0
    x=2
    while dem<n:
        if LaSNT(x):
            print(x,end=', ')
            dem+=1
        x+=1

n=nhap()
INSNT(n)
            
            
        
    
    