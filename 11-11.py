from tkinter import *

window =None
canvas=None
Xsize,Ysize=256,256

window=Tk()
canvas=Canvas(window,height=Ysize,width=Xsize)

canvas.pack()
window.mainloop()
