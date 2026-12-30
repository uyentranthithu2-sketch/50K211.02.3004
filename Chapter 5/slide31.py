def Nhap():
   L=[]
   for i in range(10):
      k=int(input())
      L=L + [k]
      #Hoac: L.append(k)
   x=int(input("x="))
   return L,x

def CauA(L,x):
   for i in range(len(L)):
      if L[i]==5:
         L[i]=x
   InKQ(L)

def InKQ(L):
   for x in L:
      print(x,end=", ")

def CauB(L,x):
   while x in L:
      L.remove(x)
   InKQ(L)
      
   
L,x=Nhap()
CauA(L,x)
print()
CauB(L,x)
