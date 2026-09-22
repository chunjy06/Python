inStr = input("문자열을 입력해 주세요.")

for i in range(len(inStr)-1, -1, -1):
    print('%c' % inStr[i], end='')
