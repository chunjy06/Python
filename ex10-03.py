from tkinter import *
from tkinter import ttk

window=Tk()
## window.iconbitmap("python.icon")
baseTab=ttk.Notebkko(window)

tabDog=ttk.Frame(baseTab)
baseTab.add(tadDog, test='강아지')
tabCat=ttk.Frame(baseTab)
baseTab.add(tabCat,text='고양이')

baseTab.pack(expend=1,fill="both")

photoDog=PhotoImage(file="gif/dog7.gif")
labelDog=Label(tabDog,image=photoDog)
labelDog.pack()

photoCat=PhotoImage(file="gif/cat7.gif")
labelCat=Label(tabCat,image=photoCat)
labelCat.pack()

window.mainloop()
