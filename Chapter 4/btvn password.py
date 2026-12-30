import random
def Nhap():
    dai=random.randint(7,10)
    return dai

def TaoMatKhau():
    mk=''
    for i in range(dai):
        kt=chr(random.randint(33,126))
        mk=mk+kt
    return mk

def InKQ():
    print('Mật khẩu mới của bạn là:',TaoMatKhau())
    
dai=Nhap()
InKQ()

    
        
        
    
    
    
    
    