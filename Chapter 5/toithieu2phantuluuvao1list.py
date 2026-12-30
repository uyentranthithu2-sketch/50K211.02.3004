#  Viết chương trình nhập vào một dãy các số nguyên (tối thiểu 2 phần tử), lưu vào một list L:
# Thực hiện các yêu cầu sau:

# Thêm số 10 vào cuối list L.
# Thêm số 4 vào vị trí thứ 2 (index 1) trong list L.
# Xóa phần tử có giá trị 8 khỏi list L.
# Xóa phần tử đầu tiên và in ra danh sách sau khi xóa.
# Input

# Một dòng, 1 dãy các số nguyên, mỗi số cách nhau bởi 1 dấu cách.
# Output

# Một dòng, 1 dãy số nguyên, mỗi số cách nhau bởi 1 dấu cách.
# TEST 1: Input:

# Sao chép
# 5 2 3 8 6
# Output:

# Sao chép
# 4 2 3 6 10
def Nhap():
    L=list(map(int,input().split()))
    return L
def Tinh(L):
    L.append(10)
    return L
def Tinh2(L):
    L.insert(1,4)
    return L
def Tinh3(L):
    L.remove(8)
    return L
def Tinh4(L):
    del(L[1])
    return L
    

    

L=Nhap() 
# L=Tinh(L) 
# print(L) 
L=Tinh(L)
L=Tinh2(L)
L=Tinh3(L)
L=Tinh4(L)
print(*L)