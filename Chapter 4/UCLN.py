# Viết chương trình nhập vào một số nguyên dương n(n>=1), 
# nhập từng cặp hai số nguyên dương a và b.
#  Hãy in ra ước số chung lớn nhất của các cặp số a và b.
#  Biết rằng: số nguyên dương p gọi là ước số chung lớn nhất của a và b, 
#  khi a và b cùng chia hết cho p và p lớn nhất
def Nhap():
    n = int(input('Nhập số nguyên dương n (n >= 1): '))
    if n < 1:
        print("Vui lòng nhập n lớn hơn hoặc bằng 1.")
        return Nhap()
    return n

def UCLN(a, b):
    min_ab = min(a, b)
    for i in range(min_ab, 0, -1):
        if a % i == 0 and b % i == 0:
            return i

def main():
    n = Nhap()
    for i in range(n):
        a = int(input(f'Nhập số nguyên dương a cho cặp thứ {i + 1}: '))
        b = int(input(f'Nhập số nguyên dương b cho cặp thứ {i + 1}: '))
        if a <= 0 or b <= 0:
            print("Vui lòng nhập a và b là số nguyên dương.")
            continue
        ucln = UCLN(a, b)
        print(f"ƯCLN của {a} và {b} là: {ucln}")

# Chương trình chính
main()




# def main():
#     n = Nhap()
#     for i in range(n):
#         while True:  # Vòng lặp vô hạn để yêu cầu nhập lại cho đến khi đúng
#             a = int(input(f'Nhập số nguyên dương a cho cặp thứ {i + 1}: '))
#             b = int(input(f'Nhập số nguyên dương b cho cặp thứ {i + 1}: '))
#             if a > 0 and b > 0:
#                 break  # Nếu a và b đều dương, thoát khỏi vòng lặp
#             print("Vui lòng nhập a và b là số nguyên dương.")  # Thông báo chỉ khi nhập sai
#         ucln = UCLN(a, b)
#         print(f"ƯCLN của {a} và {b} là: {ucln}")

# # Chương trình chính
# main()