import turtle // turtle이라는 파이썬 모듈을 불러옴.
거북이 모양의 커서를 움직이면서 그림을 그릴 수 있게 해줌.

turtle.shape('turtle') // 커서의 모양을 거북이(turtle) 모양으로 바꿈

turtle.forward(200) // 거북이를 현재 바라보는 방향으로 200만큼 앞으로 이동
turtle.right(90) // 거북이를 오른쪽으로 90도 회전

turtle.forward(200)
turtle.right(90)

turtle.forward(200)
turtle.right(90)

turtle.forward(200)
turtle.right(90)
// x4번 반복

turtle.done()
// 거북이 그래픽 창을 계속 열어 둠. 이게 없으면 프로그램이 끝나면서 창이 바로 닫힐 수 있음.
