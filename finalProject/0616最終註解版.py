import tkinter as tk
from tkinter import messagebox
import random
from PIL import Image, ImageTk
from itertools import combinations
from math import comb

def first():
    #建立初始視窗
    window=tk.Tk()
    window.config(bg="black")
    window.title("poker games")
    window.geometry("800x500")
    window.maxsize(800,500)

#判斷集合的所有元素是否都包含在指定集合中
    def issubset(lst1, lst2):
        for i in lst1:
            if i not in lst2:
                return False
        return True

#牌型判斷及計分
    def judge(lst):
        if lst==[]:
            return 0
        all_lst = list(combinations(lst, 5)) + \
            list(combinations(lst, 3))+list(combinations(lst, 2))
        #五張牌、三張牌、兩張牌的所有排列組合相加放進all_lst裡面
        tmp_lst = lst.copy()
        for i in all_lst:
            num = []#數字
            suit = []#花色
            global point#分數
            point = 0
            for j in i:
                num.append(j//4+1)
                suit.append(j%4)#花色
            num.sort()
            # 同花順
            if len(num) == 5 and len(set(num)) == 5 and (num[0]+4 == num[4] or num == [1, 10, 11, 12, 13]) and len(set(suit)) == 1:
            #總牌數為5，數字有5種，第一張牌數字+4=第五張牌之數字，或是特殊牌型10 11 12 13 A，一種花色
                if 2 in num:
                    point += 15*200#若2在同花順中，則分數為15乘以200
                elif 1 in num:
                    point += 14*200#若 A 在同花順中，則分數為14乘以200
                else:
                    point += num[4]*200#其他為第五張牌(數字最大)乘以200
            #鐵支
            elif len(num) == 5 and len(set(num)) == 2 and num[1] == num[3]:
            #總牌數為5，數字有2種，照數字大小依序排列鐵支的第二張牌和第四張牌會相同
                if num[2] <= 2:
                    num[2] += 13
                point += 100*num[2]
                #若鐵支的數字為A或2的話 他們要加13，分數乘以100，其他則用數字乘以100
            #順子
            elif len(num) == 5 and len(set(num)) == 5 and (num[0]+4 == num[4] or num == [1, 10, 11, 12, 13]):
            #總牌數為5，數字有5種，第一張牌數字+4=第五張牌之數字，或是特殊牌型10 11 12 13 A，花色有兩種以上
                if 2 in num:
                    point += 15*50#若2在順子中，則分數為15乘以50
                elif 1 in num:
                    point += 14*50#若 A 在順子中，則分數為14乘以50
                else:
                    point += num[4]*50#其他為第五張牌(數字最大)乘以50
            #葫蘆
            elif len(num) == 5 and len(set(num)) == 2 and num[1] != num[3]:
                if num[2] <= 2:
                    num[2] += 13
                point += 30*num[2]
                #若葫蘆的第三張牌數字為A或2的話 他們要加13，分數乘以30，其他則用數字乘以30
            #條  
            elif len(num)==3 and len(set(num))==1:#總牌數3張，一種數字
                if num[0] <= 2:
                    num[0] += 13
                point += 10*num[0]
                #若條的第一張牌數字為A或2的話 他們要加13，分數乘以10，其他則用數字乘以10
            #對
            elif len(num)==2 and len(set(num))==1:#總牌數2張，一種數字
                if num[0] <= 2:
                    num[0] += 13
                point += 5*num[0]
            #若對的第一張牌數字為A或2的話 他們要加13，分數乘以5，其他則用數字乘以5
            else:
                continue
            for j in i:
                if j in tmp_lst:
                    tmp_lst.remove(j)
            return point+judge(list(tmp_lst))
        for i in tmp_lst:
            point+=i
            return point
    #用來判斷每一張牌的位置有沒有發到牌
    check_card = [ 0, 0, 0, 0 # 1 梅花 菱形 愛心 黑桃
                 , 0, 0, 0, 0 # 2
                 , 0, 0, 0, 0 # 3
                 , 0, 0, 0, 0 # 4
                 , 0, 0, 0, 0 # 5
                 , 0, 0, 0, 0 # 6
                 , 0, 0, 0, 0 # 7
                 , 0, 0, 0, 0 # 8
                 , 0, 0, 0, 0 # 9
                 , 0, 0, 0, 0 # 10
                 , 0, 0, 0, 0 # 11
                 , 0, 0, 0, 0 # 12
                 , 0, 0, 0, 0 # 13
                  ]
    class choice:
        def maker():
            tk.messagebox.showinfo("遊戲製作者","交管系114詹佳宜\n交管系114趙昱安\n交管系114蘇雅琳\n交管系114廖令真")
        def regulation():
            tk.messagebox.showinfo("遊戲規則","1.2或4位玩家\n2.共52張牌，不含鬼牌\n3.每位玩家拿13張牌\n4.J=11,Q=12,K=13,A=14,2=15，其餘依牌上數字算分數\n5.最後將玩家所有牌的分數相加並和其他玩家比大小")
        def picture():
            root=tk.Toplevel()
            root.title("牌型及得分說明")
            root.geometry("600x350")
            img = Image.open('C:\\Users\\gen20\\OneDrive\\桌面\\牌型.png')
            img_resize=img.resize((600,350))
            img2=ImageTk.PhotoImage(img_resize)
            mycanvas=tk.Canvas(root, width=600, height=350)
            mycanvas.pack()
            mycanvas.create_image(0,0, anchor="nw", image=img2)
            root.mainloop()
        menubar=tk.Menu(window)
        filemenu=tk.Menu(menubar)
        menubar.add_cascade(label="選項",menu=filemenu)
        filemenu.add_command(label='關於我們', command=maker)
        filemenu.add_separator()
        filemenu.add_command(label='離開遊戲', command=window.destroy)
        helpmenu=tk.Menu(menubar)
        menubar.add_cascade(label="說明",menu=helpmenu)
        helpmenu.add_command(label='遊戲規則', command=regulation)
        helpmenu.add_command(label='牌型及得分說明',command=picture)
        window.config(menu=menubar)

    class player:
        def __init__(self):#設空的LIST
            self.card_list = []
            while len(self.card_list) < 13:#牌數不到13
                card = int(random.random()*52) % 52#0~1隨機選一個數字(0.~)乘52(為了讓他大於1) 再除52取整數 eg.0.9x52=46.8(47)第47張牌
                if check_card[card] == 0:#如果第47個位置沒有放牌
                    check_card[card] = 1#就加一張牌
                    self.card_list.append(card)
                else:
                    while check_card[card] == 1:#如果第47個位置有放牌了

                        card = (card + 1) % 52
                    check_card[card] = 1#就加到下一個位置
                    self.card_list.append(card)
            self.card_list.sort()
            print(judge(self.card_list))#牌發完列出牌

    def gen_card_img(card):#放入撲克牌
        if card == 0:
            return Image.open("C:\\Users\\gen20\OneDrive\\桌面\\poker\\clubA.png")
        if card == 1:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamondA.png')
        if card == 2:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heartA.png')
        if card == 3:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spadeA.png')
        if card == 4:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\club2.png')
        if card == 5:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamond2.png')
        if card == 6:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heart2.png')
        if card == 7:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spade2.png')
        if card == 8:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\club3.png')
        if card == 9:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamond3.png')
        if card == 10:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heart3.png')
        if card == 11:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spade3.png')
        if card == 12:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\club4.png')
        if card == 13:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamond4.png')
        if card == 14:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heart4.png')
        if card == 15:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spade4.png')
        if card == 16:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\club5.png')
        if card == 17:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamond5.png')
        if card == 18:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heart5.png')
        if card == 19:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spade5.png')
        if card == 20:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\club6.png')
        if card == 21:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamond6.png')
        if card == 22:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heart6.png')
        if card == 23:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spade6.png')
        if card == 24:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\club7.png')
        if card == 25:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamond7.png')
        if card == 26:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heart7.png')
        if card == 27:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spade7.png')
        if card == 28:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\club8.png')
        if card == 29:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamond8.png')
        if card == 30:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heart8.png')
        if card == 31:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spade8.png')
        if card == 32:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\club9.png')
        if card == 33:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamond9.png')
        if card == 34:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heart9.png')
        if card == 35:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spade9.png')
        if card == 36:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\club10.png')
        if card == 37:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamond10.png')
        if card == 38:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heart10.png')
        if card == 39:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spade10.png')
        if card == 40:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\clubJ.png')
        if card == 41:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamondJ.png')
        if card == 42:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heartJ.png')
        if card == 43:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spadeJ.png')
        if card == 44:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\clubQ.png')
        if card == 45:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamondQ.png')
        if card == 46:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heartQ.png')
        if card == 47:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spadeQ.png')
        if card == 48:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\clubK.png')
        if card == 49:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\diamondK.png')
        if card == 50:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\heartK.png')
        if card == 51:
            return Image.open('C:\\Users\\gen20\OneDrive\\桌面\\poker\\spadeK.png')
    #將一開始介面destroy
    def destroy2():
        window.destroy()

    def one():
        global turn1#將turn1宣布成全局變數
        turn1=False
        method1=tk.Tk()#建立一新的視窗
        method1.config(bg="black")#將背景設為黑色
        method1.title("poker games")#命名
        method1.geometry("800x500")#設定大小
        method1.maxsize(1600,1000)#設定最終大小
        menubar=tk.Menu(method1)
        filemenu=tk.Menu(menubar)
        menubar.add_cascade(label="選項",menu=filemenu)#增加選項
        filemenu.add_command(label='關於我們', command=choice.maker)#增加關於我們的介紹
        filemenu.add_separator()
        filemenu.add_command(label='離開遊戲', command=method1.destroy)
        helpmenu=tk.Menu(menubar)
        menubar.add_cascade(label="說明",menu=helpmenu)
        helpmenu.add_command(label='遊戲規則', command=choice.regulation)#增加離開遊戲選項
        helpmenu.add_command(label='牌型及得分說明',command=choice.picture)#增加排型及得分的說明
        method1.config(menu=menubar)
        #destroy視窗
        def destroy1():
            method1.destroy()
    
        def twopeople():
            global turn1,method2#宣布為全局
            
            if turn1==False:
                turn1=True
                method2=tk.Tk() #建立視窗
                method2.config(bg="black")#背景為黑色
                method2.title("poker games")#命名
                method2.geometry("800x500")#設定大小
                method2.maxsize(1600,1000)#設定大小極限
                menubar=tk.Menu(method2)#
                filemenu=tk.Menu(menubar)
                menubar.add_cascade(label="選項",menu=filemenu)#增加選項選單
                filemenu.add_command(label='關於我們', command=choice.maker)#增加關於我們
                filemenu.add_separator()
                filemenu.add_command(label='離開遊戲', command=method2.destroy)#增加離開遊戲選項
                helpmenu=tk.Menu(menubar)
                menubar.add_cascade(label="說明",menu=helpmenu)#增加說明
                helpmenu.add_command(label='遊戲規則', command=choice.regulation)#增加遊戲規則
                helpmenu.add_command(label='牌型及得分說明',command=choice.picture)#增加排型及得分的說明
                method2.config(menu=menubar)
            
            player1 = player()
            player2 = player()
                    
        # set player1's cards
            label1=tk.Label(method2,text="PLAYER1",fg="white",bg="black",font=("MS UI Gothic",20))#增加label1
            label1.place(x=100,y=400)#設定位置
        
            img1 = gen_card_img(player1.card_list[0])#使用gen_card_img增加img1
            new_img1=ImageTk.PhotoImage(img1)
            player1_card1 = tk.Label(method2, image =new_img1)#增加player1_card2
            player1_card1.place(x =240, y=330)#設定位置
            #以下以此類推
            img2 = gen_card_img(player1.card_list[1])
            new_img2=ImageTk.PhotoImage(img2)
            player1_card2 = tk.Label(method2, image = new_img2)
            player1_card2.place(x =260, y=330)
        
            img3 = gen_card_img(player1.card_list[2])
            new_img3=ImageTk.PhotoImage(img3)
            player1_card3 = tk.Label(method2, image = new_img3)
            player1_card3.place(x =280, y=330)
        
            img4 = gen_card_img(player1.card_list[3])
            new_img4=ImageTk.PhotoImage(img4)
            player1_card4 = tk.Label(method2, image = new_img4)
            player1_card4.place(x = 300, y=330)
        
            img5 = gen_card_img(player1.card_list[4])
            new_img5=ImageTk.PhotoImage(img5)
            player1_card5 = tk.Label(method2, image = new_img5)
            player1_card5.place(x = 320, y=330)
        
            img6 = gen_card_img(player1.card_list[5])
            new_img6=ImageTk.PhotoImage(img6)
            player1_card6 = tk.Label(method2, image = new_img6)
            player1_card6.place(x = 340, y=330)
        
            img7 = gen_card_img(player1.card_list[6])
            new_img7=ImageTk.PhotoImage(img7)
            player1_card7 = tk.Label(method2, image = new_img7)
            player1_card7.place(x = 360, y=330)
        
            img8 = gen_card_img(player1.card_list[7])
            new_img8=ImageTk.PhotoImage(img8)
            player1_card8 = tk.Label(method2, image = new_img8)
            player1_card8.place(x = 380, y=330)
        
            img9 = gen_card_img(player1.card_list[8])
            new_img9=ImageTk.PhotoImage(img9)
            player1_card9 = tk.Label(method2, image = new_img9)
            player1_card9.place(x = 400, y=330)
        
            img10 = gen_card_img(player1.card_list[9])
            new_img10=ImageTk.PhotoImage(img10)
            player1_card10 = tk.Label(method2, image = new_img10)
            player1_card10.place(x = 420, y=330)
        
            img11 = gen_card_img(player1.card_list[10])
            new_img11=ImageTk.PhotoImage(img11)
            player1_card11 = tk.Label(method2, image = new_img11)
            player1_card11.place(x = 440, y=330)
        
            img12 = gen_card_img(player1.card_list[11])
            new_img12=ImageTk.PhotoImage(img12)
            player1_card12 = tk.Label(method2, image = new_img12)
            player1_card12.place(x = 460, y=330)
        
            img13 = gen_card_img(player1.card_list[12])
            new_img13=ImageTk.PhotoImage(img13)
            player1_card13 = tk.Label(method2, image = new_img13)
            player1_card13.place(x = 480, y=330)
        
         # set player2's cards
            label2=tk.Label(method2,text="PLAYER2",fg="white",bg="black",font=("MS UI Gothic",20))
            label2.place(x=100,y=50)
        
            img14 = gen_card_img(player2.card_list[0])
            new_img14=ImageTk.PhotoImage(img14)
            player2_card1 = tk.Label(method2, image = new_img14)
            player2_card1.place(x =480, y=5)
        
            img15 = gen_card_img(player2.card_list[1])
            new_img15=ImageTk.PhotoImage(img15)
            player2_card2 = tk.Label(method2, image = new_img15)
            player2_card2.place(x =460, y=5)
            
            img16 = gen_card_img(player2.card_list[2])
            new_img16=ImageTk.PhotoImage(img16)
            player2_card3 = tk.Label(method2, image = new_img16)
            player2_card3.place(x =440, y=5)
            
            img17 = gen_card_img(player2.card_list[3])
            new_img17=ImageTk.PhotoImage(img17)
            player2_card4 = tk.Label(method2, image = new_img17)
            player2_card4.place(x = 420, y=5)
            
            img18 = gen_card_img(player2.card_list[4])
            new_img18=ImageTk.PhotoImage(img18)
            player2_card5 = tk.Label(method2, image = new_img18)
            player2_card5.place(x = 400, y=5)
        
            img19 = gen_card_img(player2.card_list[5])
            new_img19=ImageTk.PhotoImage(img19)
            player2_card6 = tk.Label(method2, image = new_img19)
            player2_card6.place(x = 380, y=5)
            
            img20 = gen_card_img(player2.card_list[6])
            new_img20=ImageTk.PhotoImage(img20)
            player2_card7 = tk.Label(method2, image = new_img20)
            player2_card7.place(x = 360, y=5)
            
            img21 = gen_card_img(player2.card_list[7])
            new_img21=ImageTk.PhotoImage(img21)
            player2_card8 = tk.Label(method2, image = new_img21)
            player2_card8.place(x = 340, y=5)
            
            img22 = gen_card_img(player2.card_list[8])
            new_img22=ImageTk.PhotoImage(img22)
            player2_card9 = tk.Label(method2, image = new_img22)
            player2_card9.place(x = 320, y=5)
            
            img23 = gen_card_img(player2.card_list[9])
            new_img23=ImageTk.PhotoImage(img23)
            player2_card10 = tk.Label(method2, image = new_img23)
            player2_card10.place(x = 300, y=5)
            
            img24 = gen_card_img(player2.card_list[10])
            new_img24=ImageTk.PhotoImage(img24)
            player2_card11 = tk.Label(method2, image = new_img24)
            player2_card11.place(x = 280, y=5)
            
            img25 = gen_card_img(player2.card_list[11])
            new_img25=ImageTk.PhotoImage(img25)
            player2_card12 = tk.Label(method2, image = new_img25)
            player2_card12.place(x = 260, y=5)
            
            img26 = gen_card_img(player2.card_list[12])
            new_img26=ImageTk.PhotoImage(img26)
            player2_card13 = tk.Label(method2, image = new_img26)
            player2_card13.place(x = 240, y=5)
        
            def updateDisplay1(buttonString):
                display1.set(buttonString)
            display1 =tk.StringVar()#將其設定為字串類型
            display1.set('0')#預設分數為0
            
            def updateDisplay2(buttonString):
                display2.set(buttonString)
            display2 =tk.StringVar()#將其設定為字串類型
            display2.set('0')#預設分數為0
            #判斷分數輸贏
            def score():
                global player1score,player2score
                
                if player1score>player2score:
                       tk.messagebox.showinfo("result","恭喜你贏了~")
                elif player1score<player2score:
                       tk.messagebox.showinfo("result","你輸了...:(")
            global player1score,player2score#宣告全局
            updateDisplay1(str(player1score))
            updateDisplay2(str(player2score))
            player1score+=judge(player1.card_list)#將分數累加
            player2score+=judge(player2.card_list)
            btn1 = tk.Button(method2, width = 10, text = "開始遊戲", bg = 'pink', command =lambda:[updateDisplay1(str(player1score)),updateDisplay2(str(player2score)),score()])
            btn1.place(x=280,y=225)#建立開始遊戲選項

            count1=tk.Label(method2,text="分數",bg="black",fg="white",font=("微軟正黑體",12)).place(x=615,y=395)#建立P2分數label
            ent1 = tk.Label(method2, width = 10)
            ent1['textvariable'] = display1()#設定ent2
            ent1.place(x=600,y=420)#設定位置

            count2=tk.Label(method2,text="分數",bg="black",fg="white",font=("微軟正黑體",12)).place(x=615,y=25)#建立P2分數label
            ent2 = tk.Label(method2, width = 10)#設定ent2
            ent2['textvariable'] = display2 
            ent2.place(x=600,y=50)#設定位置
            
            def back():
                method2.destroy()#destroy視窗
                first()#呼叫def first
            btn2 = tk.Button(method2, width = 10, text = "回首頁", bg = 'lightyellow', command =back)#增加回首頁選項
            btn2.place(x=480,y=225)#設定位置

            def next1():
                twopeople()#呼叫def first
            btn3 = tk.Button(method2, width = 10, text = "下一局", bg = 'lightblue', command =next1)#增加回首頁選項
            btn3.place(x=380,y=225)#設定位置
                   
    
            method2.mainloop()
            
        def fourpeople():
            global turn1,method3#宣告全局變數
            if turn1==False:
                turn1=True
                method3=tk.Tk()#建立視窗
                method3.config(bg="black")#背景設定黑色
                method3.title("poker games")#命名
                method3.geometry("800x500")#設定大小
                method3.maxsize(1600,1000)#設定大小極限
                menubar=tk.Menu(method3)
                filemenu=tk.Menu(menubar)
                menubar.add_cascade(label="選項",menu=filemenu)#增加選項
                filemenu.add_command(label='關於我們', command=choice.maker)#增加關於我們選項
                filemenu.add_separator()
                filemenu.add_command(label='離開遊戲', command=method3.destroy)#增加離開遊戲
                helpmenu=tk.Menu(menubar)
                menubar.add_cascade(label="說明",menu=helpmenu)#增加說明選項
                helpmenu.add_command(label='遊戲規則', command=choice.regulation)#增加遊戲規則選項
                helpmenu.add_command(label='牌型及得分說明',command=choice.picture)#增加排型及得分說明選項
                method3.config(menu=menubar)
            #呼叫player
            player1 = player()
            player2 = player()
            player3 = player()
            player4 = player()
                        
            # set player1's cards
            label1=tk.Label(method3,text="PLAYER1",fg="white",bg="black",font=("MS UI Gothic",14))#增加label1
            label1.place(x=360,y=305)#設定大小
            #以下與上面twopeople相同
            img1 = gen_card_img(player1.card_list[0])
            new_img1=img1.resize((82,120))
            new2_img1=ImageTk.PhotoImage(new_img1)
            player1_card1 = tk.Label(method3, image =new2_img1)
            player1_card1.place(x =240, y=350)
            
            img2 = gen_card_img(player1.card_list[1])
            new_img2=img2.resize((82,120))
            new2_img2=ImageTk.PhotoImage(new_img2)
            player1_card2 = tk.Label(method3, image = new2_img2)
            player1_card2.place(x =260, y=350)
            
            img3 = gen_card_img(player1.card_list[2])
            new_img3=img3.resize((82,120))
            new2_img3=ImageTk.PhotoImage(new_img3)
            player1_card3 = tk.Label(method3, image = new2_img3)
            player1_card3.place(x =280, y=350)
            
            img4 = gen_card_img(player1.card_list[3])
            new_img4=img4.resize((82,120))
            new2_img4=ImageTk.PhotoImage(new_img4)
            player1_card4 = tk.Label(method3, image = new2_img4)
            player1_card4.place(x = 300, y=350)
            
            img5 = gen_card_img(player1.card_list[4])
            new_img5=img5.resize((82,120))
            new2_img5=ImageTk.PhotoImage(new_img5)
            player1_card5 = tk.Label(method3, image = new2_img5)
            player1_card5.place(x = 320, y=350)
            
            img6 = gen_card_img(player1.card_list[5])
            new_img6=img6.resize((82,120))
            new2_img6=ImageTk.PhotoImage(new_img6)
            player1_card6 = tk.Label(method3, image = new2_img6)
            player1_card6.place(x = 340, y=350)
            
            img7 = gen_card_img(player1.card_list[6])
            new_img7=img7.resize((82,120))
            new2_img7=ImageTk.PhotoImage(new_img7)
            player1_card7 = tk.Label(method3, image = new2_img7)
            player1_card7.place(x = 360, y=350)
            
            img8 = gen_card_img(player1.card_list[7])
            new_img8=img8.resize((82,120))
            new2_img8=ImageTk.PhotoImage(new_img8)
            player1_card8 = tk.Label(method3, image = new2_img8)
            player1_card8.place(x = 380, y=350)
            
            img9 = gen_card_img(player1.card_list[8])
            new_img9=img9.resize((82,120))
            new2_img9=ImageTk.PhotoImage(new_img9)
            player1_card9 = tk.Label(method3, image = new2_img9)
            player1_card9.place(x = 400, y=350)
            
            img10 = gen_card_img(player1.card_list[9])
            new_img10=img10.resize((82,120))
            new2_img10=ImageTk.PhotoImage(new_img10)
            player1_card10 = tk.Label(method3, image = new2_img10)
            player1_card10.place(x = 420, y=350)
            
            img11 = gen_card_img(player1.card_list[10])
            new_img11=img11.resize((82,120))
            new2_img11=ImageTk.PhotoImage(new_img11)
            player1_card11 = tk.Label(method3, image = new2_img11)
            player1_card11.place(x = 440, y=350)
            
            img12 = gen_card_img(player1.card_list[11])
            new_img12=img12.resize((82,120))
            new2_img12=ImageTk.PhotoImage(new_img12)
            player1_card12 = tk.Label(method3, image = new2_img12)
            player1_card12.place(x = 460, y=350)
            
            img13 = gen_card_img(player1.card_list[12])
            new_img13=img13.resize((82,120))
            new2_img13=ImageTk.PhotoImage(new_img13)
            player1_card13 = tk.Label(method3, image = new2_img13)
            player1_card13.place(x = 480, y=350)

             # set player2's cards
            label2=tk.Label(method3,text="PLAYER2",fg="white",bg="black",font=("MS UI Gothic",14))
            label2.place(x=360,y=150)
            
            img14 = gen_card_img(player2.card_list[0])
            new_img14=img14.resize((82,120))
            new2_img14=ImageTk.PhotoImage(new_img14)
            player2_card1 = tk.Label(method3, image = new2_img14)
            player2_card1.place(x =480, y=5)
            
            img15 = gen_card_img(player2.card_list[1])
            new_img15=img15.resize((82,120))
            new2_img15=ImageTk.PhotoImage(new_img15)
            player2_card2 = tk.Label(method3, image = new2_img15)
            player2_card2.place(x =460, y=5)
            
            img16 = gen_card_img(player2.card_list[2])
            new_img16=img16.resize((82,120))
            new2_img16=ImageTk.PhotoImage(new_img16)
            player2_card3 = tk.Label(method3, image = new2_img16)
            player2_card3.place(x =440, y=5)
            
            img17 = gen_card_img(player2.card_list[3])
            new_img17=img17.resize((82,120))
            new2_img17=ImageTk.PhotoImage(new_img17)
            player2_card4 = tk.Label(method3, image = new2_img17)
            player2_card4.place(x = 420, y=5)
            
            img18 = gen_card_img(player2.card_list[4])
            new_img18=img18.resize((82,120))
            new2_img18=ImageTk.PhotoImage(new_img18)
            player2_card5 = tk.Label(method3, image = new2_img18)
            player2_card5.place(x = 400, y=5)
            
            img19 = gen_card_img(player2.card_list[5])
            new_img19=img19.resize((82,120))
            new2_img19=ImageTk.PhotoImage(new_img19)
            player2_card6 = tk.Label(method3, image = new2_img19)
            player2_card6.place(x = 380, y=5)
            
            img20 = gen_card_img(player2.card_list[6])
            new_img20=img20.resize((82,120))
            new2_img20=ImageTk.PhotoImage(new_img20)
            player2_card7 = tk.Label(method3, image = new2_img20)
            player2_card7.place(x = 360, y=5)
            
            img21 = gen_card_img(player2.card_list[7])
            new_img21=img21.resize((82,120))
            new2_img21=ImageTk.PhotoImage(new_img21)
            player2_card8 = tk.Label(method3, image = new2_img21)
            player2_card8.place(x = 340, y=5)
            
            img22 = gen_card_img(player2.card_list[8])
            new_img22=img22.resize((82,120))
            new2_img22=ImageTk.PhotoImage(new_img22)
            player2_card9 = tk.Label(method3, image = new2_img22)
            player2_card9.place(x = 320, y=5)
            
            img23 = gen_card_img(player2.card_list[9])
            new_img23=img23.resize((82,120))
            new2_img23=ImageTk.PhotoImage(new_img23)
            player2_card10 = tk.Label(method3, image = new2_img23)
            player2_card10.place(x = 300, y=5)
            
            img24 = gen_card_img(player2.card_list[10])
            new_img24=img24.resize((82,120))
            new2_img24=ImageTk.PhotoImage(new_img24)
            player2_card11 = tk.Label(method3, image = new2_img24)
            player2_card11.place(x = 280, y=5)
            
            img25 = gen_card_img(player2.card_list[11])
            new_img25=img25.resize((82,120))
            new2_img25=ImageTk.PhotoImage(new_img25)
            player2_card12 = tk.Label(method3, image = new2_img25)
            player2_card12.place(x = 260, y=5)
            
            img26 = gen_card_img(player2.card_list[12])
            new_img26=img26.resize((82,120))
            new2_img26=ImageTk.PhotoImage(new_img26)
            player2_card13 = tk.Label(method3, image = new2_img26)
            player2_card13.place(x = 240, y=5)
            
             # set player3's cards
            label2=tk.Label(method3,text="PLAYER3",fg="white",bg="black",font=("MS UI Gothic",14))
            label2.place(x=150,y=225)
            
            img27 = gen_card_img(player3.card_list[0])
            new_img27=img27.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img27=ImageTk.PhotoImage(new_img27)
            player3_card1 = tk.Label(method3, image = new2_img27)
            player3_card1.place(x =5, y=105)
            
            img28 = gen_card_img(player3.card_list[1])
            new_img28=img28.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img28=ImageTk.PhotoImage(new_img28)
            player3_card2 = tk.Label(method3, image = new2_img28)
            player3_card2.place(x =5, y=125)

            img29 = gen_card_img(player3.card_list[2])
            new_img29=img29.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img29=ImageTk.PhotoImage(new_img29)
            player3_card3 = tk.Label(method3, image = new2_img29)
            player3_card3.place(x =5, y=145)
            
            img30 = gen_card_img(player3.card_list[3])
            new_img30=img30.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img30=ImageTk.PhotoImage(new_img30)
            player3_card4 = tk.Label(method3, image = new2_img30)
            player3_card4.place(x = 5, y=165)
            
            img31 = gen_card_img(player3.card_list[4])
            new_img31=img31.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img31=ImageTk.PhotoImage(new_img31)
            player3_card5 = tk.Label(method3, image = new2_img31)
            player3_card5.place(x = 5, y=185)
            
            img32 = gen_card_img(player3.card_list[5])
            new_img32=img32.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img32=ImageTk.PhotoImage(new_img32)
            player3_card6 = tk.Label(method3, image = new2_img32)
            player3_card6.place(x = 5, y=205)
            
            img33 = gen_card_img(player3.card_list[6])
            new_img33=img33.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img33=ImageTk.PhotoImage(new_img33)
            player3_card7 = tk.Label(method3, image = new2_img33)
            player3_card7.place(x = 5, y=225)
            
            img34 = gen_card_img(player3.card_list[7])
            new_img34=img34.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img34=ImageTk.PhotoImage(new_img34)
            player3_card8 = tk.Label(method3, image = new2_img34)
            player3_card8.place(x = 5, y=245)
            
            img35 = gen_card_img(player3.card_list[8])
            new_img35=img35.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img35=ImageTk.PhotoImage(new_img35)
            player3_card9 = tk.Label(method3, image = new2_img35)
            player3_card9.place(x = 5, y=265)
            
            img36 = gen_card_img(player3.card_list[9])
            new_img36=img36.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img36=ImageTk.PhotoImage(new_img36)
            player3_card10 = tk.Label(method3, image = new2_img36)
            player3_card10.place(x = 5, y=285)
            
            img37 = gen_card_img(player3.card_list[10])
            new_img37=img37.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img37=ImageTk.PhotoImage(new_img37)
            player3_card11 = tk.Label(method3, image = new2_img37)
            player3_card11.place(x = 5, y=305)
            
            img38 = gen_card_img(player3.card_list[11])
            new_img38=img38.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img38=ImageTk.PhotoImage(new_img38)
            player3_card12 = tk.Label(method3, image = new2_img38)
            player3_card12.place(x = 5, y=325)
            
            img39 = gen_card_img(player3.card_list[12])
            new_img39=img39.resize((82,120)).transpose(Image.Transpose.ROTATE_90)
            new2_img39=ImageTk.PhotoImage(new_img39)
            player3_card13 = tk.Label(method3, image = new2_img39)
            player3_card13.place(x = 5, y=345)
            
             # set player4's cards
            label2=tk.Label(method3,text="PLAYER4",fg="white",bg="black",font=("MS UI Gothic",14))
            label2.place(x=570,y=225)
            
            img40 = gen_card_img(player4.card_list[0])
            new_img40=img40.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img40=ImageTk.PhotoImage(new_img40)
            player4_card1 = tk.Label(method3, image = new2_img40)
            player4_card1.place(x =670, y=345)
            
            img41 = gen_card_img(player4.card_list[1])
            new_img41=img41.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img41=ImageTk.PhotoImage(new_img41)
            player4_card2 = tk.Label(method3, image = new2_img41)
            player4_card2.place(x =670, y=325)

            img42 = gen_card_img(player4.card_list[2])
            new_img42=img42.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img42=ImageTk.PhotoImage(new_img42)
            player4_card3 = tk.Label(method3, image = new2_img42)
            player4_card3.place(x =670, y=305)
            
            img43 = gen_card_img(player4.card_list[3])
            new_img43=img43.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img43=ImageTk.PhotoImage(new_img43)
            player4_card4 = tk.Label(method3, image = new2_img43)
            player4_card4.place(x = 670, y=285)
            
            img44 = gen_card_img(player4.card_list[4])
            new_img44=img44.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img44=ImageTk.PhotoImage(new_img44)
            player4_card5 = tk.Label(method3, image = new2_img44)
            player4_card5.place(x = 670, y=265)
            
            img45 = gen_card_img(player4.card_list[5])
            new_img45=img45.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img45=ImageTk.PhotoImage(new_img45)
            player4_card6 = tk.Label(method3, image = new2_img45)
            player4_card6.place(x = 670, y=245)
            
            img46 = gen_card_img(player4.card_list[6])
            new_img46=img46.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img46=ImageTk.PhotoImage(new_img46)
            player4_card7 = tk.Label(method3, image = new2_img46)
            player4_card7.place(x = 670, y=225)
            
            img47 = gen_card_img(player3.card_list[7])
            new_img47=img47.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img47=ImageTk.PhotoImage(new_img47)
            player4_card8 = tk.Label(method3, image = new2_img47)
            player4_card8.place(x = 670, y=205)
            
            img48 = gen_card_img(player4.card_list[8])
            new_img48=img48.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img48=ImageTk.PhotoImage(new_img48)
            player4_card9 = tk.Label(method3, image = new2_img48)
            player4_card9.place(x = 670, y=185)
            
            img49 = gen_card_img(player4.card_list[9])
            new_img49=img49.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img49=ImageTk.PhotoImage(new_img49)
            player4_card10 = tk.Label(method3, image = new2_img49)
            player4_card10.place(x = 670, y=165)
            
            img50 = gen_card_img(player4.card_list[10])
            new_img50=img50.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img50=ImageTk.PhotoImage(new_img50)
            player4_card11 = tk.Label(method3, image = new2_img50)
            player4_card11.place(x = 670, y=145)
            
            img51 = gen_card_img(player4.card_list[11])
            new_img51=img51.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img51=ImageTk.PhotoImage(new_img51)
            player4_card12 = tk.Label(method3, image = new2_img51)
            player4_card12.place(x = 670, y=125)
            
            img52 = gen_card_img(player4.card_list[12])
            new_img52=img52.resize((82,120)).transpose(Image.Transpose.ROTATE_270)
            new2_img52=ImageTk.PhotoImage(new_img52)
            player4_card13 = tk.Label(method3, image = new2_img52)
            player4_card13.place(x = 670, y=105)
            #以下與以上twoeole相同
            def updateDisplay1(buttonString):
                display1.set(buttonString)
            display1 =tk.StringVar()
            display1.set('0')
            
            def updateDisplay2(buttonString):   
                display2.set(buttonString)
            display2 =tk.StringVar()
            display2.set('0')

            def updateDisplay3(buttonString): 
                display3.set(buttonString)
            display3 =tk.StringVar()
            display3.set('0')
            
            def updateDisplay4(buttonString):  
                display4.set(buttonString)
            display4 =tk.StringVar()
            display4.set('0')
            #以下雨以上twopeople相同,判斷分數輸贏
            def score1():
                global player3score,player4score,player5score,player6score
                if player3score>player4score and player3score>player5score and player3score>player6score:
                    tk.messagebox.showinfo("result","恭喜你贏了~")
                elif player4score>player3score and player4score>player5score and player4score>player6score:  
                    tk.messagebox.showinfo("result","你輸了...:(\n贏家是PLAYER2")
                elif player5score>player3score and player5score>player4score and player5score>player6score:  
                    tk.messagebox.showinfo("result","你輸了...:(\n贏家是PLAYER3")
                elif player6score>player3score and player6score>player5score and player6score>player4score:  
                    tk.messagebox.showinfo("result","你輸了...:(\n贏家是PLAYER4")    
            global player3score,player4score,player5score,player6score   
            updateDisplay1(str(player3score))
            updateDisplay2(str(player4score))
            updateDisplay3(str(player5score))
            updateDisplay4(str(player6score))
            player3score+=judge(player1.card_list)
            player4score+=judge(player2.card_list)
            player5score+=judge(player3.card_list)
            player6score+=judge(player4.card_list)
            #增加開始遊戲選項
            btn1 = tk.Button(method3, width = 10, text = "開始遊戲", bg = 'pink', command =lambda:[updateDisplay1(str(player3score)),updateDisplay2(str(player4score)),updateDisplay3(str(player5score)),updateDisplay4(str(player6score)),score1()])
            btn1.place(x=280,y=225)
            #增加分數欄位
            count1=tk.Label(method3,text="分數",bg="black",fg="white").place(x=450,y=305)#設定屬性
            ent1 = tk.Label(method3, width = 7)#設定大小
            ent1['textvariable'] = display1
            ent1.place(x=480,y=305)#設定位置
            #增加分數欄位
            count2=tk.Label(method3,text="分數",bg="black",fg="white").place(x=450,y=150)#設定屬性
            ent2 = tk.Label(method3, width = 7)#設定大小
            ent2['textvariable'] = display2 
            ent2.place(x=480,y=150)#設定位置
            #增加分數欄位
            count3=tk.Label(method3,text="分數",bg="black",fg="white").place(x=180,y=250)#設定屬性
            ent3 = tk.Label(method3, width = 7)#設定大小
            ent3['textvariable'] = display3
            ent3.place(x=170,y=270)#設定位置
            #增加分數欄位
            count4=tk.Label(method3,text="分數",bg="black",fg="white").place(x=600,y=250)#設定屬性
            ent4 = tk.Label(method3, width = 7)#設定大小
            ent4['textvariable'] = display4
            ent4.place(x=590,y=270)#設定位置

            def back2():
                method3.destroy()#destroy視窗
                first()#呼叫first
            btn3 = tk.Button(method3, width = 10, text = "回首頁", bg = 'lightyellow', command =back2)#增加回首頁選項
            btn3.place(x=480,y=225)#設定位置
            
            def next2():
                fourpeople()#呼叫fourpeople
            btn2 = tk.Button(method3, width = 10, text = "下一局", bg = 'lightblue', command =next2)#增加回首頁選項
            btn2.place(x=380,y=225)#設定位置
            
            
            
            method3.mainloop()
        gamestitle1=tk.Label(method1,text="♠♥♦♣選擇遊戲人數♧♢♡♤",width=60,fg="goldenrod",bg="black",font=("微軟正黑體",28))#增加並設定label
        gamestitle1.pack()
        separate3=tk.Label(method1,text=" ",width=60,bg="black")#增加並設定label
        separate3.pack()
        #增加並設定label
        game1=tk.Button(method1,text="✦兩人遊戲✦",width=20,fg="midnightblue",bg="whitesmoke",font=("微軟正黑體",20),command=lambda :[destroy1(),twopeople()])
        game1.pack()
        #增加並設定label
        separate=tk.Label(method1,text=" ",width=60,bg="black")
        separate.pack()
        #增加並設定button
        game2=tk.Button(method1,text="✧四人遊戲✧",width=20,fg="midnightblue",bg="whitesmoke",font=("微軟正黑體",20),command=lambda :[destroy1(),fourpeople()])
        game2.pack()

        method1.mainloop()
        

    gamestitle=tk.Label(window,text="♠♥♦♣撲克牌遊戲-比大小改版♧♢♡♤",width=60,fg="goldenrod",bg="black",font=("微軟正黑體",28))#增加並設定label
    gamestitle.pack()
    separate1=tk.Label(window,text=" ",width=60,bg="black")#增加並設定label
    separate1.pack()
    separate2=tk.Label(window,text=" ",width=60,bg="black")#增加並設定label
    separate2.pack()
    #增加並設定button
    game=tk.Button(window,text="☻進入遊戲~☻",width=20,fg="midnightblue",bg="whitesmoke",font=("微軟正黑體",20),command=lambda :[destroy2(),one()])
    game.pack()


    # img = tk.PhotoImage('spadeK.jpg')
    # card1 = tk.Label(window, image = img) 
    # card1.pack()
    
    window.mainloop()

player1score=0#將分數設為
player2score=0#將分數設為0
player3score=0#將分數設為0
player4score=0#將分數設為0
player5score=0#將分數設為0
player6score=0#將分數設為0
turn1=False
# if __name__=='__main__': 這段程式碼在程式被引用時不會執行，只要自己在執行的時候會呼叫，這樣就可以避免呼叫別的檔案的函式時又被執行到。
# __name__ 是 python 中內建、隱含的變數，不必宣告即可用，當程式是直接執行時，__name__ 的值就是 __main__，當程式是被引用時，__name__ 的。
if __name__ == "__main__":
    first()

    
