# A là một người thầm lặng. A giữ khoảng cách với mọi người, tỏ ra vẻ lạnh lùng, thích những khoảng lặng tâm hồn. 
# Vì vậy hãy giúp A tìm khoảng cách lớn nhất giữa 2 phần tử liên tiếp nhé.
# Ví dụ: Với n=5, dãy số: 2 8 -2 10 4
# Cặp số 2 và 8: có độ chênh lệch | 2 - 8 | = 6 (trị tuyệt đối)
# Cặp số 8 và -2: có độ chênh lệch | 8 - (-2) | = 10
# Cặp số -2 và 10: có độ chênh lệch | -2 - 10 | = 12
# Cặp số 10 và 4: có độ chênh lệch | 10 - 4 | = 6
# Vậy khoảng cách lớn nhất giữa 2 phần tử liên tiếp là: 8
# (Gợi ý: sử dụng hàm abs(x) để trả về trị tuyệt đối của x)
# Input
# Dòng 1 nhập số nguyên dương N;
# Dòng 2 nhập N số nguyên .
# Output
# In ra độ chênh lệch lớn nhất giữa 2 phần tử liên tiếp.
# TEST 1: Input:
# 5
# 2 8 -2 10 4
# Output:
# 12
# ==================================================================
# Viết chương trình nhập vào một dãy các số nguyên và một số nguyên x, lưu vào một list L: Thực hiện các yêu cầu sau:
# 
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
# TEST 1: 
# Input:
# 10 20 30 40 50
# 15
# Output:
# 10 50
# 150
# 0
# =============================================================================
# Thực hiện các yêu cầu sau:
# Thêm số 10 vào cuối list L.
# Thêm số 4 vào vị trí thứ 2 (index 1) trong list L.
# Xóa phần tử đầu tiên có giá trị 8 khỏi list L.
# Xóa phần tử đầu tiên và in ra danh sách sau khi xóa.
# Input
# 
# Một dòng, 1 dãy các số nguyên, mỗi số cách nhau bởi 1 dấu cách.
# Output
# # Viết chương trình nhập vào một dãy các số nguyên (tối thiểu 2 phần tử), lưu vào một list L:

# Một dòng, 1 dãy số nguyên, mỗi số cách nhau bởi 1 dấu cách.
# TEST 1: 
# Input:
# 5 2 3 8 6
# Output:
# 4 2 3 6 10
# ==================================================================
# Viết chương trình nhập vào một dãy các số nguyên (tối thiểu 2 phần tử), lưu vào một list L:
# 
# Thực hiện các yêu cầu sau:
# 
# Sắp xếp list L theo thứ tự tăng dần và in list kết quả lên màn hình;
# Kiểm tra xem số 5 có trong list L hay không và in ra kết quả "Có" hoặc "Không";
# Đếm và in lên màn hình số lượng số nguyên dương chẵn và >=10;
# Input
# 
# Một dòng, 1 dãy các số nguyên, mỗi số cách nhau bởi 1 dấu cách.
# Output
# 
# Dòng 1: 1 dãy số nguyên đã được sắp xếp, mỗi số cách nhau bởi 1 dấu cách;
# Dòng 2: 1 chuỗi "Có" hoặc "Không";
# Dòng 3: 1 số nguyên dương;
# TEST 1:
# Input:
# 5 12 3 18 7 10
# Output:
# 3 5 7 10 12 18
# Có
# 3
# ==================================================================
# Viết chương trình nhập vào một dãy các số nguyên (tối thiểu 2 phần tử), lưu vào một list L1:
# 
# Thực hiện các yêu cầu sau:
# 
# Tạo một list mới L2 chỉ chứa các số chẵn từ list L1, và in kết quả lên màn hình;
# Tạo một list L3, chứa giá trị bình phương của từng phần tử trong list L2, và in kết quả lên màn hình;
# Tính và in lên màn hình giá trị trung bình cộng của các phần tử trong list L3.
# Input
# Một dòng, 1 dãy các số nguyên, mỗi số cách nhau bởi 1 dấu cách.
# Output
# Dòng 1: 1 dãy số nguyên chẵn, mỗi số cách nhau bởi 1 dấu cách, hoặc để trống;
# Dòng 2: 1 dãy số nguyên, mỗi số cách nhau bởi 1 dấu cách, hoặc để trống;
# Dòng 3: 1 số nguyên dương;
# TEST 1: Input:
# 5 2 4 3 8
# Output:
# 2 4 8
# 4 16 64
# 28
# ==================================================================
# Viết chương trình nhập vào một dãy các số nguyên (tối thiểu 2 phần tử), lưu vào một list L:
# 
# Thực hiện các yêu cầu sau:
# 
# Thêm phần tử có giá trị 100 vào list L, sao cho sau khi thực hiện tại các vị trí có số chỉ mục (0, 2, 4, 6, ..) sẽ có giá trị là 100. In list L lên màn hình;
# Nếu danh sách chứa số 3, xóa số đó khỏi list L;
# Sắp xếp danh sách theo thứ tự tăng dần và in list L lên màn hình.
# Input
# 
# Một dòng, 1 dãy các số nguyên, mỗi số cách nhau bởi 1 dấu cách.
# Output
# 
# Hai dòng, mỗi dòng là 1 dãy số nguyên, mỗi số cách nhau bởi 1 dấu cách;
# TEST 1: Input:
# 
# Copy
# 5 2 3 8 6
# Output:
# 
# Copy
# 100 5 100 2 100 3 100 8 100 6
# 2 5 6 8 100 100 100 100 100
# 
# ==================================================================

1. Tìm khoảng cách lớn nhất giữa 2 phần tử liên tiếp
python
n = int(input())
arr = list(map(int, input().split()))

max_diff = 0
for i in range(n-1):
    diff = abs(arr[i] - arr[i+1])
    if diff > max_diff:
        max_diff = diff

print(max_diff)
2. In phần tử đầu/cuối, tổng, và số lần xuất hiện của x
python
arr = list(map(int, input().split()))
x = int(input())

print(arr[0], arr[-1])
print(sum(arr))
print(arr.count(x))
3. Thêm, xóa phần tử trong list
python
arr = list(map(int, input().split()))

arr.append(10)              # thêm số 10 cuối list
arr.insert(1, 4)            # thêm số 4 vào vị trí index 1
if 8 in arr:
    arr.remove(8)           # xóa phần tử đầu tiên có giá trị 8
arr.pop(0)                  # xóa phần tử đầu tiên

print(*arr)
4. Sắp xếp, kiểm tra số 5, đếm số chẵn >=10
python
arr = list(map(int, input().split()))

arr.sort()
print(*arr)

print("Có" if 5 in arr else "Không")

count = sum(1 for x in arr if x % 2 == 0 and x >= 10)
print(count)
5. Tạo list L2 (số chẵn), L3 (bình phương), và trung bình cộng
python
arr = list(map(int, input().split()))

L2 = [x for x in arr if x % 2 == 0]
L3 = [x**2 for x in L2]

print(*L2)
print(*L3)
if L3:
    print(sum(L3)//len(L3))
else:
    print(0)
6. Thêm 100 vào các vị trí chẵn, xóa số 3, sắp xếp
python
arr = list(map(int, input().split()))

new_list = []
for i in range(len(arr)):
    new_list.append(100)
    new_list.append(arr[i])
print(*new_list)

if 3 in new_list:
    new_list.remove(3)

new_list.sort()
print(*new_list)