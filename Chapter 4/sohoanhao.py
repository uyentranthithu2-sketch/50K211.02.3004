def Nhap():
    n=int(input())
    return n

def LaSoHoanHao(x):
    s=0
    for i in range(1,x,1):
        if x%i==0:
            s=s+i
    if s==x:
        return True
    else:
        return False 
                
def InKQ(n):
    c=0
    x=1
    while x<=n:
        if LaSoHoanHao(x):
            print(x,end=' ')
            c=c+1
        x=x+1
    print()
    print(c)
    
n=Nhap()
InKQ(n)
        
        
            
        