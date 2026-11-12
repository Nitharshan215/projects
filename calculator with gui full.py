from tkinter import *
import tkinter.font as font

root=Tk()
root.geometry("240x360")
root.title("calculator")

e=Entry(root,width=38,border=6,bg="beige")
e.grid(row=0,column=0,columnspan=4,pady=4)

def button_click(num):
    e.insert(END,str(num))

def add():
    global c,f_num
    f_num=e.get()
    e.delete(0,END)
    c="add"

def sub():
    global c,f_num
    f_num=e.get()
    e.delete(0,END)
    c="min"

def mult():
    global c,f_num
    f_num=e.get()
    e.delete(0,END)
    c="mul"

def div():
    global c,f_num
    f_num=e.get()
    e.delete(0,END)
    c="div"

def eq():
    global c,f_num
    s_num=e.get()
    e.delete(0,END)
    try:
        if(c=="add"):
            e.insert(0,float(f_num)+float(s_num))
        elif(c=="min"):
            e.insert(0,float(f_num)-float(s_num))
        elif(c=="mul"):
            e.insert(0,float(f_num)*float(s_num))
        elif(c=="div"):
            if(s_num=="0"):
                e.insert(0,"Math Error")
            else:
                e.insert(0,float(f_num)/float(s_num))
    except ValueError:
        e.insert(0,"Syntax Error")
            

def clear():
    e.delete(0,END)

num7=Button(root,text="7",width=7,height=4,command=lambda: button_click(7),bg="#25AAAB")
num8=Button(root,text="8",width=7,height=4,command=lambda:button_click(8),bg="#25AAAB")
num9=Button(root,text="9",width=7,height=4,command=lambda:button_click(9),bg="#25AAAB")

numAC=Button(root,text="AC",width=7,height=4,command=clear,bg="#FFAA00")

num4=Button(root,text="4",width=7,height=4,command=lambda:button_click(4),bg="#25AAAB")
num5=Button(root,text="5",width=7,height=4,command=lambda:button_click(5),bg="#25AAAB")
num6=Button(root,text="6",width=7,height=4,command=lambda:button_click(6),bg="#25AAAB")

numdiv=Button(root,text="/",width=7,height=4,command=div,bg="#FFFFAB")

num1=Button(root,text="1",width=7,height=4,command=lambda:button_click(1),bg="#25AAAB")
num2=Button(root,text="2",width=7,height=4,command=lambda:button_click(2),bg="#25AAAB")
num3=Button(root,text="3",width=7,height=4,command=lambda:button_click(3),bg="#25AAAB")

nummul=Button(root,text="*",width=7,height=4,command=mult,bg="#FFFFAB")

num0=Button(root,text="0",width=16,height=3,command=lambda:button_click(0),bg="#25AAAB")

numadd=Button(root,text="+",width=7,height=3,command=add,bg="#FFFFAB")
nummin=Button(root,text="-",width=7,height=3,command=sub,bg="#FFFFAB")

numeq=Button(root,text="=",width=25,height=3,command=eq,bg="#00FFAB")
numdot=Button(root,text=".",width=7,height=3,command=lambda: button_click("."),bg="#25AAAB")

num7.grid(row=1,column=0)
num8.grid(row=1,column=1)
num9.grid(row=1,column=2)

numAC.grid(row=1,column=3)

num4.grid(row=2,column=0)
num5.grid(row=2,column=1)
num6.grid(row=2,column=2)

numdiv.grid(row=2,column=3)

num1.grid(row=3,column=0)
num2.grid(row=3,column=1)
num3.grid(row=3,column=2)

nummul.grid(row=3,column=3)

num0.grid(row=4,column=0,columnspan=2)

nummin.grid(row=4,column=2)
numadd.grid(row=4,column=3)

numeq.grid(row=5,column=0,columnspan=3)
numdot.grid(row=5,column=3)

root.mainloop()

