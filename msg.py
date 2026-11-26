from tkinter import *
from tkinter import messagebox

root=Tk()
root.title('msgbox')
root.iconbitmap('images/app.ico')
root.geometry("240x240")

def showmsg():
    messagebox.showinfo("The message","But I am not lucky ")
    messagebox.showwarning("The confused warning","Ok??")
    messagebox.showerror("The angry error","What do you mean by Ok?")
    r=messagebox.askyesno("The question","Are you mocking ME?")
    if(r==1):
        re=messagebox.askokcancel("The decision","That's it\nI'm going to close")
        if(re==1):
            messagebox.showerror("Anger","Are you trying to GHOST me?\nI will expose your data")
            messagebox.showwarning("Failure","Last warning to you?")
            messagebox.showinfo("Resign","Respectful Microsoft\nI'm resigning my job as a personal computer and all its compatibilities.Bye\nyours faithful\nWindows 10")
            root.quit()
        else:
            messagebox.showinfo("Not satisfy","That's good\nHowever you will need me right?\nBut Im not satisfied\n so GO OVER")
    else:
        re=messagebox.askyesnocancel("Doubt","Then OK\nMy question is:\nDo you ever stylize me??")
        if(re==1):
            r=messagebox.askquestion('fear',"That's good\nWait\nWill you ever sell me??")
            if(r=="yes"):
                messagebox.showerror("The final statement","That's it.Bye")
                root.quit()
            else:
                messagebox.showinfo("Victory","I'm smiling\n you made me happy\nHave a lucky day")
                root.quit()
        elif(re==0):
            r=messagebox.askretrycancel("Showoff","NO?!!!!\nWHAT DO YOU MEAN BY NO?\nAm I looking like a moron to you?\nNow I'm trying to stylize on my own to SHOW THE GLORY OF STYLIZATION!")
            if(r==1):
               messagebox.showwarning("Anger","You ARE mocking me.\nThis is your last warning.\nIf this happen again you will face it")
               messagebox.showerror("frustration","you are a psycho.\nI'm out")
               root.quit()
            else:
                messagebox.showinfo('Decision',"so you're going to slylize me,aren't you?")
                messagebox.showwarning("condition","That's my user\nIf you try to do anything smart to cheat me...\nI will wipe your data and expose your privacy in internet\nBe careful\nBYE")
                root.quit()

def bye():
    r=messagebox.askquestion("About Bye","Are you sure?!")
    if(r=="yes"):
        messagebox.showerror("Scold","You're a coward.\nYou cannot get away from me.\nYOU WILL FACE ME. THE TRUUUUTH!....")
        messagebox.showinfo("Condition","So go and click\n I'm feeling lucky")

    else:
        messagebox.warning("Stupidity","That's my user.Don't do anything stupid.Ok???")
    
Label(root,text="Hi,I'm your PC").pack()
Button(root,text="I'm feeling lucky",command=showmsg).pack()
Button(root,text="Bye",command=bye).pack()

root.mainloop()
