Listed=float(input("Nhap gia niem yet: "))
Discount=float(input("Nhap chiet khau: "))
VAT=(Listed-Discount)*0.01
Price=Listed-Discount+VAT
print("Gia ban: ",Price)
