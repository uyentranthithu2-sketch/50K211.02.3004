#1 cốc = 16 thìa canh
#1 muỗng canh = 3 thìa cà phê
#Ví dụ:59 thìa cà phê→ "1 cốc, 3 muỗng canh, 2 thìa cà phê"
# 59 ÷ 48 (1 cốc) = 1 cốc dư 11
# 11 ÷ 3 (1 muỗng canh) = 3 muỗng canh dư 2
# Còn lại 2 thìa cà phê 

def Nhap():
    x=int(input('Số lượng:'))
    y=input('Đơn vị(cốc,thìa canh,thìa cà phê):')
    return x,y

def Kiemtra(y):
    while True:
        if y=='cốc' or y=='thìa canh' or y=='thìa cà phê':
            break
        print('Hãy nhập lại!!! Chỉ đơn vị cốc,thìa canh,thìa cà phê')

def Tinh(x,y):
    su_dung_mot_coc=16*3
    su_dung_mot_thia_canh=3
    if y=='cốc':
        tat_ca_thia_ca_phe=x*su_dung_mot_coc
    elif y=='thìa canh':
        tat_ca_thia_ca_phe=x*su_dung_mot_thia_canh
    else:
        tat_ca_thia_ca_phe=x
    so_luong_coc=tat_ca_thia_ca_phe//su_dung_mot_coc
    so_luong_con_lai=tat_ca_thia_ca_phe%su_dung_mot_coc
    so_luong_thia_canh=so_luong_con_lai//su_dung_mot_thia_canh
    so_luong_thia_ca_phe=so_luong_con_lai%su_dung_mot_thia_canh
    return so_luong_coc,so_luong_thia_canh,so_luong_thia_ca_phe

def InKQ():
    print('Sử dụng được:',end=' ')
    if so_luong_coc>0:
        print(f'{so_luong_coc} cốc',end='')
    if so_luong_thia_canh>0:
        if so_luong_coc>0:
            print(',',end=' ')
        print(f'{so_luong_thia_canh} thìa canh',end='')
    if so_luong_thia_ca_phe>0:
        if so_luong_coc>0 or so_luong_muong_canh>0:
            print(',',end=' ')
        print(f'{so_luong_thia_ca_phe} thìa cà phê',end='')

x,y=Nhap()
so_luong_coc,so_luong_thia_canh,so_luong_thia_ca_phe=Tinh(x,y)
InKQ()

        
        
        
        
            
        
        
    
    
    
        
        
        
    
    
 
            
            
        
    