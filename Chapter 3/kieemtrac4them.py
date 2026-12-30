# Viết chương trình Python nhập vào ba số nguyên dương N, A, B. Yêu cầu:
# 
# Xây dựng hàm kiểm tra một số có thỏa điều kiện hay không.
# 
# Xây dựng hàm tính tổng: Tính tổng các số từ 1 đến N: chia hết cho A hoặc B; nhưng không chia hết cho cả hai
# 
# Input Specification (Đầu vào)
# Copy
# Nhập ba số nguyên dương N, A, B.
# Output Specification (Đầu ra)
# Copy
# Tổng các số thỏa điều kiện.
# Sample Input
# Copy
# 20
# 3
# 5
# Sample Output
# Copy
# Sum is:48


# Một bãi giữ xe kiểm tra vé theo quy tắc:
# 
# Số vé là số nguyên dương.
# Vé hợp lệ nếu tổng các chữ số của vé chia hết cho 7.
# Viết chương trình nhập n (n>0) là số lượng vé cần kiểm. Sau đó lần lượt nhập n vé từ bàn phím. Nếu n không thỏa điều kiện thì dừng chương trình
# 
# Yêu cầu:
# 
# Copy
# Viết hàm kiểm tra vé hợp lệ và đếm số vé hợp lệ trong N vé.
# Input Specification (Đầu vào)
# Copy
# Dòng 1: số nguyên n
# n dòng tiếp theo: mỗi dòng một số vé
# Output Specification (Đầu ra)
# Copy
# Số lượng vé hợp lệ.
# Sample Input
# Copy
# 5
# 123
# 49
# 28
# 111
# 70
# Sample Output
# Copy
# Valid tickets:3
def is_valid_ticket(ticket):
    total = 0
    
    # Tính tổng chữ số bằng while
    while ticket > 0:
        digit = ticket % 10
        total = total + digit
        ticket = ticket // 10
    
    if total % 7 == 0:
        return True
    else:
        return False


# Nhập số lượng vé
n = int(input())

# Kiểm tra n
if n <= 0:
    print("n khong hop le")
else:
    count = 0

    # Nhập và kiểm tra từng vé
    for i in range(n):
        ticket = int(input())
        if is_valid_ticket(ticket):
            count = count + 1

    # In kết quả
    print("Valid tickets:" + str(count))


# Một bãi giữ xe kiểm tra vé theo quy tắc:
# 
# Số vé là số nguyên dương.
# Vé hợp lệ nếu tổng các chữ số của vé chia hết cho 7.
# Viết chương trình nhập n (n>0) là số lượng vé cần kiểm. Sau đó lần lượt nhập n vé từ bàn phím. Nếu n không thỏa điều kiện thì dừng chương trình
# 
# Yêu cầu:
# 
# Copy
# Viết hàm kiểm tra vé hợp lệ và đếm số vé hợp lệ trong N vé.
# Input Specification (Đầu vào)
# Copy
# Dòng 1: số nguyên n
# n dòng tiếp theo: mỗi dòng một số vé
# Output Specification (Đầu ra)
# Copy
# Số lượng vé hợp lệ.
# Sample Input
# Copy
# 5
# 123
# 49
# 28
# 111
# 70
# Sample Output
# Copy
# Valid tickets:3

def phan_loai(trong_luong):
    if trong_luong < 100:
        return "Light"
    elif trong_luong < 500:
        return "Medium"
    else:
        return "Heavy"


# Nhập số chuyến
# n = int(input("Nhập số chuyến xe: "))
# 
# if n <= 0:
#     print("Dữ liệu không hợp lệ")
# else:
#     dem_light = 0
#     dem_medium = 0
#     dem_heavy = 0
# 
#     for i in range(n):
#         tl = float(input("Nhập trọng lượng chuyến " + str(i+1) + ": "))
# 
#         if tl <= 0:
#             continue  # bỏ qua
# 
#         loai = phan_loai(tl)
# 
#         if loai == "Light":
#             dem_light = dem_light + 1
#         elif loai == "Medium":
#             dem_medium = dem_medium + 1
#         else:
#             dem_heavy = dem_heavy + 1
# 
#     # In kết quả
#     print("Light:", dem_light)
#     print("Medium:", dem_medium)
#     print("Heavy:", dem_heavy)