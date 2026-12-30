def NhapSoThuc(so):
    while True:
        try:
            x=float(input(f"{so}="))
        except:
            print("Khong hop le!!!")
        else:
            return x
        
def NhapToanTu():
    while True:
        tt=input("Toan tu: ")
        if tt!="+" and tt!="-" and tt!="*" and tt!="/":
            print("Khong hop le!!!")
        else:
            return tt
    
def Nhap():
    a=NhapSoThuc("a")
    b=NhapSoThuc("b")
    tt=NhapToanTu()
    return a,b,tt

def Tinh(a,b,tt):
    if tt=="+":
        return a+b
    elif tt=="-":
        return a-b
    elif tt=="*":
        return a*b
    else:
        try:
            kq=a/b
        except:
            print("Khong chia duoc!!!")
        else:
            return kq


while True:
    a,b,tt=Nhap()
    kq=Tinh(a,b,tt)
    
    print(f"{a}{tt}{b}={kq}")
    
    tiep=input("Tiep tuc: ")
    if tiep=="t" or tiep=="T":
        break

