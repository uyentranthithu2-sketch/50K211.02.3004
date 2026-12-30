# Chương 5 - Ôn tập. Bài 9
# Viết chương trình nhập vào một dãy các số nguyên và một số nguyên x,
#  lưu vào một list L: Thực hiện các yêu cầu sau:
# In phần tử đầu tiên và phần tử cuối cùng trong list L;
# Tính tổng các phần tử trong list L và in ra kết quả.
# Đếm số lần xuất hiện của x trong list L.
# Input
# Dòng 1: nhập một dãy các số nguyên, mỗi số cách nhau bởi 1 dấu cách;
# Dòng 2: nhập một số nguyên x.
# Output
# Dòng 1: 2 số nguyên, cách nhau bởi 1 dấu cách, là giá trị của phần tử đầu tiên và phần tử cuối cùng trong list L;
# Dòng 2: 1 số nguyên, là giá trị tổng các phần tử trong list L;
# Dòng 3: 1 số nguyên, là số lần xuất hiện của x trong list L.
# TEST 1: Input:
# Sao chép
# 10 20 30 40 50
# 15
# Output:
# Sao chép
# 10 50
# 150
# 0
def Nhap():
    L=list(map(int,input().split())) 
    x=int(input())
    return L,x
def Dong1(L,x):
    print(L[0],end=' ')
    print(L[-1])
def Dong2(L,x):
    tong=0
    for i in range(len(L)):
        tong=tong+L[i]
    print(tong) 
def Dong3(L,x):
    print(L.count(x))
L,x=Nhap()
Dong1(L,x)
Dong2(L,x)
Dong3(L,x) 