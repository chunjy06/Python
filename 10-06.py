from tkinter import *
from tkinter import messagebox

def myFunc():
    messagebox.showinfo("강아지 버튼","내가 좀 강아쥐?")
    
window = Tk()
window.title("이미지 버튼")

photo=PhotoImage(file="gif/dog2.gif")
button1=Button(window, image=photo,command=myFunc)

button1.pack()


window.mainloop()
