from tkinter import *

def myFunc():
    if radio.get()==1:
        label1.configure(text="파이썬")
    elif radio.get()==2:
        label1.configure(text="C++")
    else:
        label1.configure(text="Java")
    
window = Tk()
window.title("라디오 버튼")
window.geometry("400x200")

radio=IntVar()
rb1=Radiobutton(window, text="파이썬",variable=radio, value=1, command=myFunc)
rb2=Radiobutton(window, text="C++",variable=radio,value=2,command=myFunc)
rb3=Radiobutton(window, text="Java",variable=radio,value=3,command=myFunc)

label1=Label(window,text="선택한 언어 : ",fg="red")

rb1.pack()
rb2.pack()
rb3.pack()
label1.pack()


window.mainloop()
