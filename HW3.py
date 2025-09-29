x=eval(input('請輸入1~30之數:'))
for i in range (1,x+1):
    print(" "*(x-i),"*"*(2*i-1))
for i in range(1,x+1):
    print(" "*(i-1),"*"*(2*x-2*i+1))
n=eval(input('請輸入2~100之數'))

a=0
for x in range(2,n):
    a=a+1
    for y in range(2,x):
        if x%y==0:
            a=a-1
            break
    else:
        print(x,end='\t')
print("總共有",a,"個質數")
