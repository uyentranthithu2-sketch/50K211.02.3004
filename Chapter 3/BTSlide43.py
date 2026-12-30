n=int(input('n='))
nbandau=n
dem=0
if n==0:
    print('0 co 1 chu so')
elif n>=0:      
    while n>0:
        n=n//10
        dem=dem+1
    print(f'{nbandau} co {dem} chu so')