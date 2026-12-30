# # Viết chương trình nhập từ bàn phím
# # 10 số nguyên, lưu trữ vào 1 List; và
# # nhập một số nguyên x. Yêu cầu sử
# # dụng hàm.

# # a. Tìm tất cả các phần tử có giá trị
# # bằng 5 và thay bằng x. In kết quả lên
# # màn hình;

# # b. Xóa tất cả các phần tử có giá trị
# # bằng x xuất hiện trong tập hợp trên.
# # In kết quả lên màn hình.
# Ví dụ:
# 1
# 2
# 3
# 4
# 5
# 5
# 5
# 8
# 9
# 5
# x=10
# Cau a:
# 1, 2, 3, 4, 10, 10, 10, 8, 9, 10,
# Cau b:
# 1, 2, 3, 4, 8, 9,
def Nhap():
    L=[]
    for i in range(10):
        n=int(input())
        L.append(n)
    x=int(input("x="))
    return L,x
def Thay(L,x):
    for i in range( len(L)):
        if L[i]==5:
           L[i]=x
    return L

def InKQ(L):
    print('Cau a:')
    for i in range(len(L)):
        print(L[i],end=', ') 

L,x=Nhap()
L=Thay(L,x)
InKQ(L) 
    