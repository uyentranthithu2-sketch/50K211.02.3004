import random
import time
dice=[random.randint(1,6) for _ in range(3)]
print("Đang mở bát...")
for i,d in enumerate(dice,1):
    time.sleep(1)
    print(f"Xúc xắc {i}: {d}")
total=sum(dice)
print(f"Tổng: {total}")
if total <=10:
    print("Kết quả:tài")
else:
    print("Kết quả:xỉu")