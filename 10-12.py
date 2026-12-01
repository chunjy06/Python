from tkinter import *
from time import *

window = Tk()
window.title("사진 앨범")
window.geometry("700x500")

photoList = [None] * 9
fnameList = ["jeju1.gif", "jeju2.gif", "jeju3.gif",
             "jeju4.gif", "jeju5.gif", "jeju6.gif",
             "jeju7.gif", "jeju8.gif", "jeju9.gif"]

num = 0

def clickNext():
    global num
    num += 1
    if num > 8:
        num = 0
    photo = PhotoImage(file="gif/" + fnameList[num])
    pLabel.configure(image=photo)
    pLabel.image = photo

def clickPrev():
    global num
    num -= 1
    if num < 0:
        num = 8
    photo = PhotoImage(file="gif/" + fnameList[num])
    pLabel.configure(image=photo)
    pLabel.image = photo

btnPrev = Button(window, text="<< 이전", command=clickPrev)
btnNext = Button(window, text="다음 >>", command=clickNext)
photo = PhotoImage(file="gif/" + fnameList[0])
pLabel = Label(window, image=photo)

btnPrev.place(x=250, y=10)
btnNext.place(x=400, y=10)
pLabel.place(x=15, y=50)

window.mainloop()
