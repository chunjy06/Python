from tkinter import *

window = Tk()
window.title("윈도우 창에 사진 출력")

photo = PhotoImage(file="gif/dog.gif")
label1 = Label(window, image=photo)

label1.pack()

window.mainloop()
