chu_cai=["A","B","C","D","E","F","G","H","K","L"]
n=int(input())
chuoi=str(n)
ma_hoa=" "
for i in range(len(chuoi)):
    vi_tri=int(i)
    ma_hoa=ma_hoa+chu_cai[vi_tri]
print(ma_hoa)