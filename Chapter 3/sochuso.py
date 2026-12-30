n=int(input('n='))
dem=0
nbandau=n
while nbandau>0:  
    nbandau=nbandau//10
    dem=dem+1

print(dem)



# n = int(input("n = "))
# 
# if n < 0:
#     print("Vui lòng nhập số không âm!")
# else:
#     dem = 0
#     temp = n   # giữ lại giá trị ban đầu để không mất
# 
#     while temp > 0:
#         temp = temp // 10
#         dem = dem + 1
# 
#     print("Số chữ số của", n, "là:", dem)


# n = int(input("n = "))
# tong = 0
# temp = n
# 
# while temp > 0:
#     chu_so = temp % 10      # lấy chữ số cuối
#     tong = tong + chu_so    # cộng vào tổng
#     temp = temp // 10       # bỏ chữ số cuối
# 
# print("Tổng các chữ số của", n, "là:", tong)
