from tkinter import *

window = Tk()
window.title(" 버튼 정렬")
window.geometry("400x200")

button1=Button(window, text="버튼1")
button2=Button(window, text="버튼2")
button3=Button(window, text="버튼3")

button1.pack(side=LEFT)
button2.pack(side=LEFT)
button3.pack(side=LEFT)



window.mainloop()
