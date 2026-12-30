# Chương 5 - Ôn tập. Bài 11
# Viết chương trình nhập vào một dãy các số nguyên (tối thiểu 2 phần tử), lưu vào một list L:
# Thực hiện các yêu cầu sau:
# Sắp xếp list L theo thứ tự tăng dần và in list kết quả lên màn hình;
# Kiểm tra xem số 5 có trong list L hay không và in ra kết quả "Có" hoặc "Không";
# Đếm và in lên màn hình số lượng số nguyên dương chẵn và >=10;
# Input
# Một dòng, 1 dãy các số nguyên, mỗi số cách nhau bởi 1 dấu cách.
# Output
# Dòng 1: 1 dãy số nguyên đã được sắp xếp, mỗi số cách nhau bởi 1 dấu cách;
# Dòng 2: 1 chuỗi "Có" hoặc "Không";
# Dòng 3: 1 số nguyên dương;
# TEST 1:
# Input:
# Sao chép
# 5 12 3 18 7 10
# Output:
# Sao chép
# 3 5 7 10 12 18
# Có
# 3
def Nhap():
    L=list(map(int,input().split()))
    return L
def Dong1(L):
    L.sort()
    return L
def Dong2(L):
    if 5 in L:
        print('Có')
    else:
        print('Không') 
def Dong3(L):
    dem=0
    for i in range(len(L)):
        if L[i]%2==0 and L[i]>=10:
            dem=dem+1
    return dem 
L=Nhap()
L=Dong1(L)
print(*L)
Dong2(L) 
dem=Dong3(L) 
print(dem) 
