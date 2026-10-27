ch = ""
num1, num2 = 0, 0

while True:
    num1 = int(input("첫 번째 숫자를 입력하세요 : "))
    num2 = int(input("두 번째 숫자를 입력하세요 : "))
    # 1. 연산자는 문장 그대로 받아야 하므로 int()를 제외합니다.
    ch = input("연산자를 입력하세요 : ") 
    
    if ch == "+":
        print("%d + %d = %d " % (num1, num2, num1 + num2))
    elif ch == "-":
        print("%d - %d = %d " % (num1, num2, num1 - num2))
    elif ch == "*":
        print("%d * %d = %d " % (num1, num2, num1 * num2))
    elif ch == "/":
        # 0으로 나누는 에러를 방지하는 코드가 있으면 더 안전합니다.
        if num2 == 0:
            print("0으로 나눌 수 없습니다.")
        else:
            print("%d / %d = %.2f " % (num1, num2, num1 / num2))
    elif ch == "%":
        # 2. 문자열 포맷팅 안에서 % 기호 자체를 출력하려면 %% 로 써야 합니다.
        print("%d %% %d = %d " % (num1, num2, num1 % num2))
    elif ch == "//":
        print("%d // %d = %d " % (num1, num2, num1 // num2))
    elif ch == "**":
        print("%d ** %d = %d " % (num1, num2, num1 ** num2))
    else:
        print("연산자를 잘못 입력했습니다.")
