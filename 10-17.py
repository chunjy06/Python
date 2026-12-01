from tkinter import *
from tkinter import messagebox
 
window=Tk()
window.geometry("400x400")

mainMenu=Menu(window)
window.config(menu=mainMenu)

fileMenu=Menu(mainMenu)
mainMenu.add_cascade(label="파일", menu=fileMenu)
editMenu=Menu(mainMenu)
mainMenu.add_cascade(label="편집", menu=fileMenu)
ViewMenu=Menu(mainMenu)
mainMenu.add_cascade(label="보기", menu=fileMenu)
helpMenu=Menu(mainMenu)
mainMenu.add_cascade(label="도움말", menu=fileMenu)

fileMenu.add_command(label="새파일")
fileMenu.add_command(label="열기")
fileMenu.add_command(label="저장")
fileMenu.add_command(label="다른 이름으로 저장")
fileMenu.add_separator()
fileMenu.add_command(label="종료")

window.mainloop()
