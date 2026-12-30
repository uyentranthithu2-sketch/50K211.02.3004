# Toán tử in và not
# ▪ Bài tập:
# - Nhập từ bàn phím một chuỗi ký tự st;
# - Nếu st không tồn tại trong list L thì thêm st vào L;
# - Lặp lại công việc trên cho đến khi nhập vào một ký tự rỗng;
# - In giá trị của các phần tử trong list L lên màn hình.

# Ví dụ:
# An
# An
# Binh
# Binh
# Lan

# ['An','Binh','Lan']
def Nhap():
    L=[] 
    while True: 
        st=input()
        if st=='':
            break
        if st not in L:
            L=L+[st]
    return L
def InKQ(L):
    print(L)

L=Nhap()
InKQ(L) 
        