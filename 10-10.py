from tkinter import *

window = Tk()
window.title(" 버튼 정렬")
window.geometry("400x400")

btnList=[None]*5
for i in range(0,5):
    btnList[i]=Button(window,text="버튼"+str(i+1))
                      
for btn in btnList:
    btn.pack(side=BOTTOM,fill=X,padx=10,pady=10)


window.mainloop()
