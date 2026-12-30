def Nhap():
    a=float(input('a='))
    b=float(input('b='))
    toantu=input('Toan tu:')
    return a,b,toantu 
def Tinh(a,b,toantu):
    if toantu=='+':
        return a+b 
    if toantu=='-':
        return a-b
    if toantu=='*':
        return a*b
    if toantu=='/':
        if b==0:
            print('NO')
        else:
            return a/b
while True:
    a,b,toantu=Nhap()
    print(Tinh(a,b,toantu)) 
    
    nhap=input('Tieptuc:')
    if nhap=='T' or nhap=='t':
        break 