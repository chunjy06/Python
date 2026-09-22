import turtle
import random

## 함수선언부
def screenLeftClick(x,y):
    global r,g,b
    r=random.random()
    g=random.random()
    b=random.random()
    turtle.pencolor((r,g,b))
    turtle.pendown()
    turtle.goto(x,y)

def screenRightClick(x,y):
    turtle.penup()
    turtle.goto(x,y)

    r=random.random()
    g=random.random()
    b=random.random()
    turtle.color((r,g,b))

    tSize=random.randrange(1,10)
    turtle.shapesize(tSize)
    
    tAngle=random.randrange(0,360)
    turtle.right(tAngle)
    turtle.stamp()
    
    
    

## 변수 선언부
pSize = 10
r,g,b = 0.0, 0.0, 0.0

## 메인 코드부
turtle.title('거북이로 그림 그리기')
turtle.shape('turtle')
turtle.pensize(pSize)

turtle.onscreenclick(screenLeftClick,1)
turtle.onscreenclick(screenRightClick,3)

tertle.done()

