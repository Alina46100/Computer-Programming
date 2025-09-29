import os
HW=open("C:\\Users\\angel\\Desktop\\計算機程式\\1.txt","w")
HW.write("121")
HW.close()

HW=open("C:\\Users\\angel\\Desktop\\計算機程式\\1.txt","r")
HWa=HW.read(1)
#print(HWa)
HW.close()

HW=open("C:\\Users\\angel\\Desktop\\計算機程式\\1.txt","r")
HW.seek(1)
HWb=HW.read(1)
#print(HWb)
HW.close()

HW=open("C:\\Users\\angel\\Desktop\\計算機程式\\1.txt","r")
HW.seek(2)
HWc=HW.read(1)
#print(HWc)
HW.close()

a=int(HWa)
b=int(HWb)
c=int(HWc)
x1=((-b)+(b**2-4*a*c)**0.5)/(2*a)
x2=((-b)-(b**2-4*a*c)**0.5)/(2*a)
print("一元二次方程式之解x1=",x1,"一元二次方程式之解x2=",x2)
x1s=str(x1)
x2s=str(x2)

HW=open("C:\\Users\\angel\\Desktop\\計算機程式\\1.txt","a")
HW.write("一元二次方程式之解x1=")
HW.write(x1s)
HW.write("一元二次方程式之解x2=")
HW.write(x2s)
HW.close()

HW=open("C:\\Users\\angel\\Desktop\\計算機程式\\1.txt","r")
HWr=HW.read()
print(HWr)
HW.close()

#just for checking
#HW=open("C:\\Users\\angel\\Desktop\\計算機程式\\1.txt","r")
#HWf=HW.read()
#print(HWf)
