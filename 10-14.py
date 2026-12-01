from tkinter import *
from tkinter import messagebox

# 1. 함수 이름을 아래 bind와 일치시킴
def clickImage(event):
    messagebox.showinfo("마우스", "토끼에서 마우스 버튼이 클릭됨")

window = Tk()
window.geometry("400x400")

# 4. 경로에 실제 파일이 있는지 확인 필요 (rabit.gif -> rabbit.gif 등)
photo = PhotoImage(file="gif/rabbit.gif")
label1 = Label(window, image=photo)

# 2. '=' 대신 '.' 사용 / 3. 이벤트 형식 "<Button-1>" 사용
label1.bind("<Button-1>", clickImage)
label1.pack(expand=1, anchor=CENTER)

window.mainloop()
