import tkinter
##Question1
window1=tkinter.Tk()
window1.title('BMI計算器')
window1.geometry("500x300")

label1=tkinter.Label(window1,text="請輸入身高(公分)")
label1.pack()
num1=tkinter.DoubleVar()
entry1=tkinter.Entry(window1,width=10,textvariable=num1)
entry1.pack()

label2=tkinter.Label(window1,text="請輸入體重(公斤)")
label2.pack()
num2=tkinter.DoubleVar()
entry2=tkinter.Entry(window1,width=10,textvariable=num2)
entry2.pack()

result=tkinter.DoubleVar()

def calculate():
    h=num1.get()
    w=num2.get()
    result.set(w*10000/h**2)

button1=tkinter.Button(window1,width=10,text="計算BMI",command=calculate)
button1.pack()
entry3=tkinter.Entry(window1,width=10,textvariable=result)
entry3.pack()

window1.mainloop()
##Question1 finished
##Question2
import tkinter
import math
import tkinter.messagebox##有Attribute error
import re
window2=tkinter.Tk()
window2.title('計算機')
window2.geometry("300x270")

contentVar = tkinter.StringVar(window2, '')
contentEntry = tkinter.Entry(window2, textvariable=contentVar)
contentEntry['state'] = 'readonly'
contentEntry.place(x=20, y=10, width=260, height=30)

value = ['sin','cos','tan','一個提醒','(',')','e','π','C', '.', '√', '*', '0', '1', '2', '/', '3', '4', '5', '-', '6', '7', '8', '+', '//', '9', '**', '=']

index = 0
for row in range(7):
    for col in range(4):
        d = value[index]
        index += 1
        btnDigit = tkinter.Button(window2, text=d, command=lambda x=d: onclick(x))
        btnDigit.place(x=20 + col * 70, y=50 + row * 30, width=50, height=20)

def onclick(btn):
    
    operation = ('+', '-', '*', '/', '**', '//')
    
    content = contentVar.get()
    
    if content.startswith('.'):
        content = '0' + content
    
    if btn in '0123456789':
    
        content += btn
    elif btn == '.':
    
        lastPart = re.split(r'\+|-|\*|/', content)[-1]
        if '.' in lastPart:
            
            tkinter.messagebox.showerror('error', '小數點重複出現')
            return
        else:
            content += btn
    elif btn == 'C':
        
        content = ''
    elif btn == '=':
        try:
        
            content = str(eval(content))
        except:
            tkinter.messagebox.showerror('error', '表達有誤')
            return
    elif btn in operation:
        if content.endswith(operation):
            tkinter.messagebox.showerror('error', '運算符號連續出現')
            return
        content += btn
    elif btn == '√':
        
        n = content.split('.')
        
        if all(map(lambda x: x.isdigit(), n)):
            content = eval(content) ** 0.5
        else:
            tkinter.messagebox.showerror('error', '表達有誤(請先按數字再開根號)')
            return
    elif btn == 'π':
        content += str(math.pi)

    elif btn == 'e':
        content = str(math.e)

    elif btn == '(':
        content += '('

    elif btn == ')':
        content += ')'

    elif btn == 'sin':
        content += "math.sin("

    elif btn == 'cos':
        content += "math.cos("

    elif btn == 'tan':
        content += "math.tan("

    elif btn == '一個提醒':
        content += "請記得三角函數的' ) '"
        
    contentVar.set(content)


window2.mainloop()
