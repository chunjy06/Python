from tkinter import *

window = Tk()
window.title("윈도우 창에 사진 출력")

photo1 = PhotoImage(file="gif/cat.gif")
label1 = Label(window, image=photo1)
photo2 = PhotoImage(file="gif/cat2.gif")
label2 = Label(window, image=photo2)

label1.pack(side=LEFT)
label2.pack()


window.mainloop()
