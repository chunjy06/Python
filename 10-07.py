from tkinter import *
from tkinter import messagebox

def myFunc():
    if chk.get()==0:
        messagebox.showinfo("","체크 버튼이 꺼졌어요.")
    else:
        messagebox.showinfo("","체크 버튼이 켜졌어요.")

    
window = Tk()
window.title("체크 버튼")

chk=IntVar()
cb1=Checkbutton(window, text="클릭해보세요",variable=chk,command=myFunc)

cb1.pack()


window.mainloop()
