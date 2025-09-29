import random
n=[1,2,3,4,5,6,7,8,9,10,11,12,13]
f=[1,2,3,4]
random.shuffle(n)
random.shuffle(f)
for i in range(6):
    a=random.choice(n)
    b=random.choice(f)
    tuplei=(b,a)
    print(tuplei)
