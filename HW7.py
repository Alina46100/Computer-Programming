#HW-CH6 發牌
import random
poker=list(range(52))
for i in range(52):
    color=i//13+1
    point=i%13+1
    poker[i]=(point,color)

random.shuffle(poker)
playerA=poker[:13]
print("Player A's cards are :\n", playerA)

playerA_point=list(range(13))
for i in range(13):
    playerA_point[i]=playerA[i][0]  #0是point,1是color
    
playerA_point.sort()    #整理
print("The points for player A:",playerA_point)

point_counter={}    #empty dict
for i in playerA_point:
    point_counter[i]=point_counter.get(i,0)+1

a=[]
straight=0
for i in point_counter.keys():
    a.append(i)
total=0
for i in range(1,len(a)):
    if a[i-1]==a[i]-1:
        total+=1
        if total==4:
            straight=1
        elif a[len(a)-4]==10 and a[len(a)-3]==11 and a[len(a)-2]==12 and a[len(a)-1]==13 and a[0]==1:
                straight==1
    else:
        total=0
if straight==1:
    print("*** There is Straight for Player A ***")
            
A_pc=list(point_counter.values())
num_pair=A_pc.count(2)
num_triple=A_pc.count(3)

#check full house
if(2 in point_counter.values()) and (3 in point_counter.values()):
    print("*** There is Full House for Player A ***")
elif num_triple>=2:
    print("*** There is Full House for Player A ***")

#check Four-of-a-Kind
if 4 in point_counter.values():
    print("*** There is Four-of-a-Kind for Player A ***")

print('\t')

##以上playerA

playerB=poker[13:26]
print("Player B's cards are :\n", playerB)

playerB_point=list(range(13))
for i in range(13):
    playerB_point[i]=playerB[i][0]  #0是point,1是color
    
playerB_point.sort()    #整理
print("The points for player B:",playerB_point)

point_counter={}    #empty dict
for i in playerB_point:
    point_counter[i]=point_counter.get(i,0)+1

a=[]
straight=0
for i in point_counter.keys():
    a.append(i)
total=0
for i in range(1,len(a)):
    if a[i-1]==a[i]-1:
        total+=1
        if total==4:
            straight=1
        elif a[len(a)-4]==10 and a[len(a)-3]==11 and a[len(a)-2]==12 and a[len(a)-1]==13 and a[0]==1:
                straight==1
    else:
        total=0
if straight==1:
    print("*** There is Straight for Player B ***")
            
B_pc=list(point_counter.values())
num_pair=B_pc.count(2)
num_triple=B_pc.count(3)

#check full house
if(2 in point_counter.values()) and (3 in point_counter.values()):
    print("*** There is Full House for Player B ***")
elif num_triple>=2:
    print("*** There is Full House for Player B ***")

#check Four-of-a-Kind
if 4 in point_counter.values():
    print("*** There is Four-of-a-Kind for Player B ***")

print('\t')
##以上playerB

playerC=poker[26:39]
print("Player C's cards are :\n", playerC)

playerC_point=list(range(13))
for i in range(13):
    playerC_point[i]=playerC[i][0]  #0是point,1是color
    
playerC_point.sort()    #整理
print("The points for player C:",playerC_point)

point_counter={}    #empty dict
for i in playerC_point:
    point_counter[i]=point_counter.get(i,0)+1

a=[]
straight=0
for i in point_counter.keys():
    a.append(i)
total=0
for i in range(1,len(a)):
    if a[i-1]==a[i]-1:
        total+=1
        if total==4:
            straight=1
        elif a[len(a)-4]==10 and a[len(a)-3]==11 and a[len(a)-2]==12 and a[len(a)-1]==13 and a[0]==1:
                straight==1
    else:
        total=0
if straight==1:
    print("*** There is Straight for Player C ***")
            
C_pc=list(point_counter.values())
num_pair=C_pc.count(2)
num_triple=C_pc.count(3)

#check full house
if(2 in point_counter.values()) and (3 in point_counter.values()):
    print("*** There is Full House for Player C ***")
elif num_triple>=2:
    print("*** There is Full House for Player C ***")

#check Four-of-a-Kind
if 4 in point_counter.values():
    print("*** There is Four-of-a-Kind for Player C ***")

print('\t')
##以上playerC

playerD=poker[39:52]
print("Player D's cards are :\n", playerD)

playerD_point=list(range(13))
for i in range(13):
    playerD_point[i]=playerD[i][0]  #0是point,1是color
    
playerD_point.sort()    #整理
print("The points for player D:",playerD_point)

point_counter={}    #empty dict
for i in playerD_point:
    point_counter[i]=point_counter.get(i,0)+1

a=[]
straight=0
for i in point_counter.keys():
    a.append(i)
total=0
for i in range(1,len(a)):
    if a[i-1]==a[i]-1:
        total+=1
        if total==4:
            straight=1
        elif a[len(a)-4]==10 and a[len(a)-3]==11 and a[len(a)-2]==12 and a[len(a)-1]==13 and a[0]==1:
                straight==1
    else:
        total=0
if straight==1:
    print("*** There is Straight for Player D ***")
            
D_pc=list(point_counter.values())
num_pair=D_pc.count(2)
num_triple=D_pc.count(3)

#check full house
if(2 in point_counter.values()) and (3 in point_counter.values()):
    print("*** There is Full House for Player D ***")
elif num_triple>=2:
    print("*** There is Full House for Player D ***")

#check Four-of-a-Kind
if 4 in point_counter.values():
    print("*** There is Four-of-a-Kind for Player D ***")

print('\t')
##以上playerD
