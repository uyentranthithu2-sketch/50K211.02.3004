# Chương 5 - Ôn tập. Bài 12
# Viết chương trình nhập vào một dãy các số nguyên (tối thiểu 2 phần tử), lưu vào một list L1:
# Thực hiện các yêu cầu sau:
# Tạo một list mới L2 chỉ chứa các số chẵn từ list L2, và in kết quả lên màn hình;
# Tạo một list L3, chứa giá trị bình phương của từng phần tử trong list L2, và in kết quả lên màn hình;
# Tính và in lên màn hình giá trị trung bình cộng của các phần tử trong list L3.
# Input
# Một dòng, 1 dãy các số nguyên, mỗi số cách nhau bởi 1 dấu cách.
# Output
# Dòng 1: 1 dãy số nguyên chẵn, mỗi số cách nhau bởi 1 dấu cách, hoặc để trống;
# Dòng 2: 1 dãy số nguyên, mỗi số cách nhau bởi 1 dấu cách, hoặc để trống;
# Dòng 3: 1 số nguyên dương;
# TEST 1: Input:
# Sao chép
# 5 2 4 3 8
# Output:
# Sao chép
# 2 4 8
# 4 16 64
# 28
def Nhap():
    L=list(map(int,input().split()))
    return L
def L2(L):
    L2=[]
    for i in range(len(L)):
        if L[i]%2==0:
            L2=L2+ [L[i] ]
    return L2 
def L3(L2):
    L3=[]
    for i in range(len(L2)):
        bp=L2[i]**2 
        L3=L3+[bp]
    return L3
def L4(L3):
    tong=0  
    for i in range(len(L3)):
        tong=tong+L3[i]
    return tong
L=Nhap()
L2=L2(L)
print(*L2) 
L3=L3(L2)
print(*L3)

# Kiểm tra xem L3 có rỗng không để tránh lỗi chia cho 0
if len(L3) > 0:
    tong = L4(L3)  # Tính tổng các phần tử trong L3
    print(int(tong / len(L3)))  # Tính giá trị trung bình  
#Note:Sai mot th chia 0 (đã sửa) 
