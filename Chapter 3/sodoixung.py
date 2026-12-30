n=int(input())
modau=n
i=0
while n>0:
    socuoi=n%10
    i=i*10+socuoi
    n=n//10
if modau==i:
    print("True")
else:
    print("False")