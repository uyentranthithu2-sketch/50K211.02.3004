def Kiemtra(N,A,B):
    tong=0
    for i in range(1,N+1):
        if (i%A==0 and i%B!=0) or (i%B==0 and i%A!=0):
            tong=tong+i
    return tong
def InKQ(kq):
    print(f'Sum is:{kq}')
    
N=int(input())
if N>0:
    A=int(input())
    B=int(input())
    kq=Kiemtra(N,A,B)
    InKQ(kq)
        
        
