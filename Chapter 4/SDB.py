# Nhập vào một số nguyên n(n>=1) và dãy n số nguyên dương. 
# Đếm xem trong dãy số đó có bao nhiêu số đặc biệt. 
import math

def Nhap():
    n = int(input('Nhập số nguyên dương n (n >= 1): '))
    if n < 1:
        print("Vui lòng nhập n lớn hơn hoặc bằng 1.")
        return Nhap()
    return n

def la_so_chinh_phuong(k):
    can_bac_hai = math.sqrt(k)
    return int(can_bac_hai) ** 2 == k

def main():
    n = Nhap()
    so_dac_biet_count = 0

    for i in range(n):
        while True:
            x = int(input(f'Nhập số nguyên dương thứ {i + 1}: '))
            if x > 0:
                break
            print("Vui lòng nhập số nguyên dương.")

        if la_so_chinh_phuong(x):
            so_dac_biet_count += 1

    print(f"Số lượng số đặc biệt (số chính phương) trong dãy là: {so_dac_biet_count}")

# Chương trình chính
main()