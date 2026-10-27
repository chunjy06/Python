N, num = 0, 1

N = int(input("숫자를 입력하세요 : "))

for i in range(1, N + 1):
    line = ""

    if i % 2 == 1:
        for k in range(i):
            line += str(num) + " "
            num += 1
    else:
        temp = num + i - 1
        for k in range(i):
            line += str(temp) + " "
            temp -= 1  
            num += 1   

    print(line)
