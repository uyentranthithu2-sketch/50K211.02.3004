# Viết chương trình nhập vào số điện năng tiêu thụ S của một hộ gia đình, đơn giá mức một M1 và đơn giá mức hai M2. Hãy tính và in lên màn hình số tiền điện phải trả. Biết rằng, tiền được được tính bằng công thức sau:
# 
# PhaiTra = TienDien + VAT
# 
# Nếu S <= 100 thì: TienDien = S x M1
# 
# Nếu S > 100 thì: TienDien=100 x M1 + (S-100) x M2
# 
# VAT = TienDien x 10%
# 
# PhaiTra=TienDien+TienDien x 0.1 = TienDien x (1+0.1)=TienDien x 1.1
# 
# Input Specification (Đầu vào)
# Yêu cầu xây dựng các hàm sau:
# 
# Hàm nhap() thực hiện việc nhập vào M1, M2 và S
# Output Specification (Đầu ra)
# Hàm tiendien(M1,M2,S) thực hiện in lên màn hình nội dung sau:
# 
# So dien nang tieu thu la: S chu
# 
# So tien phai tra la: PHAITRA
# 
# Sample 1
# CONG VIEC
# ----------------------------------    
# So 1: Nhap M1, M2 va S
# So 2: Tinh so tien phai tra
# So 0: Thoat
# ----------------------------------    
# Moi ban chon cong viec: 1
# M1 = 500
# M2 = 700
# S = 900
# CONG VIEC
# ----------------------------------    
# So 1: Nhap M1, M2 va S
# So 2: Tinh so tien phai tra
# So 0: Thoat
# ----------------------------------    
# Moi ban chon cong viec: 2
# So dien nang tieu thu la: 900 chu  
# So tien phai tra la: 671000.0
# CONG VIEC
# ----------------------------------    
# So 1: Nhap M1, M2 va S
# So 2: Tinh so tien phai tra
# So 0: Thoat
# ----------------------------------    
# Moi ban chon cong viec: 0
# Sample 2
# CONG VIEC
# ----------------------------------    
# So 1: Nhap M1, M2 va S
# So 2: Tinh so tien phai tra
# So 0: Thoat
# ----------------------------------    
# Moi ban chon cong viec: 2
# So dien nang tieu thu la: 0 chu
# So tien phai tra la: 0.0
# CONG VIEC
# ----------------------------------    
# So 1: Nhap M1, M2 va S
# So 2: Tinh so tien phai tra
# So 0: Thoat
# ----------------------------------    
# Moi ban chon cong viec: 1
# M1 = 500
# M2 = 700
# S = 900
# CONG VIEC
# ----------------------------------    
# So 1: Nhap M1, M2 va S
# So 2: Tinh so tien phai tra
# So 0: Thoat
# ----------------------------------    
# Moi ban chon cong viec: 2
# So dien nang tieu thu la: 900 chu     
# So tien phai tra la: 671000.0
# CONG VIEC
# ----------------------------------    
# So 1: Nhap M1, M2 va S
# So 2: Tinh so tien phai tra
# So 0: Thoat
# ----------------------------------    
# Moi ban chon cong viec: 0