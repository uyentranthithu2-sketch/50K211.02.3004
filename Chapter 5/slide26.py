# Toán tử in và not
# ▪ Bài tập:
# - Cho một List L lưu trữ họ tên của các SV:

# L=["An", "Binh", "Nam"]

# - Nhập từ bàn phím một chuỗi ký tự st là họ tên của một SV bất kỳ;
# - Nếu chuỗi st đã xuất hiện trong list thì thông báo SV này đã tồn tại và yêu
# cầu nhập lại tên khác. Còn lại, thì thêm họ tên SV này vào list và kết thúc
# nhập;
# - In lên màn hình list L trên.

# Ví dụ:
# An
# Da ton tai
# Binh
# Da ton tai
# Ngoc
# ["An", "Binh", "Nam“, “Ngoc”]
def Nhap():
    L=['An','Binh','Nam']
    ten=input()
    while True:# Lap neu chua co thi them vo va dung nhap 
        if ten not in L:
            L.append(ten)
            break 
        elif ten in L: #co roi thi thong bao , nhap cai khac
            print('Da ton tai')
            ten=input()
    return L
def InKQ(L):
    print(L)
L=Nhap()
InKQ(L) 