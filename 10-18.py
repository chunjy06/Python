from tkinter import *
from tkinter import messagebox

def func_open():
    messagebox.showinfo("메뉴 선택","열기 메뉴를 선택함")

def func_exit():
    window.quit()
    window.destroy()
    
window=Tk()
window.geometry("400x400")

mainMenu=Menu(window)
window.config(menu=mainMenu)

fileMenu=Menu(mainMenu)
mainMenu.add_cascade(label="파일", menu=fileMenu)
editMenu=Menu(mainMenu)
mainMenu.add_cascade(label="편집", menu=editMenu)
ViewMenu=Menu(mainMenu)
mainMenu.add_cascade(label="보기", menu=ViewMenu)
helpMenu=Menu(mainMenu)
mainMenu.add_cascade(label="도움말", menu=helpMenu)

fileMenu.add_command(label="새파일")
fileMenu.add_command(label="열기",command=func_open)
fileMenu.add_command(label="저장")
fileMenu.add_command(label="다른 이름으로 저장")
fileMenu.add_separator()
fileMenu.add_command(label="종료",command=func_exit)

window.mainloop()
