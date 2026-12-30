# Chương 5 - Ôn tập. Bài 13
# Viết chương trình nhập vào một dãy các số nguyên (tối thiểu 2 phần tử), lưu vào một list L:
# Thực hiện các yêu cầu sau:
# Thêm phần tử có giá trị 100 vào list L, sao cho sau khi thực hiện tại các vị trí có số chỉ mục (0, 2, 4, 6, ..) sẽ có giá trị là 100. In list L lên màn hình;
# Nếu danh sách chứa số 3, xóa số đó khỏi list L;
# Sắp xếp danh sách theo thứ tự tăng dần và in list L lên màn hình.
# Input
# Một dòng, 1 dãy các số nguyên, mỗi số cách nhau bởi 1 dấu cách.
# Output
# Hai dòng, mỗi dòng là 1 dãy số nguyên, mỗi số cách nhau bởi 1 dấu cách;
# TEST 1: Input:
# Sao chép
# 5 2 3 8 6
# Output:
# Sao chép
# 100 5 100 2 100 3 100 8 100 6
# 2 5 6 8 100 100 100 100 100
def Nhap():
    L=list(map(int,input().split()))
    return L
def Dong1(L):
    # for i in range(0,len(L)+1 ): #cách ni sai 
    #     if i%2==0:
    #         L.insert(i,100)
    i=0
    while i<len(L):           #Phải dùng cách duyệt ni C3  
        L.insert(i,100) #Bởi vì :Thêm 100 vào vt chẵn nếu dùng for thì hắn thay đổi chiều dài dãy=>sai 
        i=i+2
    return L 
def Xoa3(L):
    for i in range(len(L)): #Duyệt để xóa sạch mọi số 3 trong list 
        if 3 in L:
            L.remove(3)
    return L
def Sapxep(L):
    L.sort()
    return L

        
L=Nhap()
L=Dong1(L)
print(*L) 
L=Xoa3(L)
L=Sapxep(L)
print(*L) 