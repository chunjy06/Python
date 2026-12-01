from tkinter import *

window = None
canvas = None
Xsize, Ysize = 1024, 1024
inImage = []

def loadImage(fname):
    global inImage, Xsize, Ysize
    fp = open(fname, 'rb')

    for i in range(0, Xsize):
        tmpList = []
        for k in range(0, Ysize):
            data = int(ord(fp.read(1)))
            tmpList.append(data)
        inImage.append(tmpList)
    fp.close()

def displayImage(image):
    global Xsize, Ysize
    rgbString = ""

    for i in range(0, Xsize):
        tmpString = ""
        for k in range(0, Ysize):
            data = image[i][k]
            tmpString += "#%02x%02x%02x " % (data, data, data)
        rgbString += "{" + tmpString + "} "
    paper.put(rgbString)

window = Tk()
window.title("흑백 사진 보기")
canvas = Canvas(window, height=Ysize, width=Xsize)
paper = PhotoImage(height=Ysize, width=Xsize)

canvas.create_image((Xsize/2, Ysize/2), image=paper, state="normal")

filename = "flower1024.raw"
loadImage(filename)
displayImage(inImage)

canvas.pack()
window.mainloop()
