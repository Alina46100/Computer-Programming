#HW1
numbers=(eval(input("請輸入一組數字")))
def a(numbers):
    sum=0
    n1=0
    for i in numbers:
        sum=sum+i
        n1=n1+1
    return sum/n1
l=len(numbers)
vu=0
for n in range(l):
    vu=vu+numbers[n]
va=vu/l
a1=0
for m in range(l):
    a1=a1+(numbers[m]-va)**2
x=a1/l

print("算術平均數為",a(numbers),"變異數為",x)
#HW2
import time
import calendar
from datetime import date
year=date.today().year
month=date.today().month
print(time.asctime())
print(calendar.month(year,month))
#HW3
p1=eval(input("請輸入本金:"))
p2=eval(input("請輸入年利率:"))
p3=eval(input("請輸入年數:"))
def sum(p1,p2,p3):
    return p1*pow((1+p2),p3)
print("複利本利和為",sum(p1,p2,p3))
