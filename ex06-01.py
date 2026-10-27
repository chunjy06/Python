# 1. 쉼표(,) 오타 수정
i, k, heartNum = 0, 0, 0
numStr, ch, heartStr = "", "", ""

if __name__ == "__main__":
    # 2. nmStr을 numStr로 변수명 통일
    numStr = input("숫자를 여러개 입력하세요 : ")
    print("")
    
    i = 0
    # 3. while True 대문자 수정
    while True:
        # 안전하게 루프 안에서 글자를 하나씩 가져옵니다.
        ch = numStr[i]
        heartNum = int(ch)

        heartStr = ""
        for k in range(0, heartNum):
            # 4. 'W'를 역슬래시 '\'로 수정하여 하트(♥) 문자로 변경
            heartStr += "\u2665"  
            # (k += 1 은 자동으로 처리되므로 삭제)

        # 5. haertStr 오타를 heartStr로 수정
        print(heartStr)

        i += 1
        # i가 입력된 문자열의 길이를 벗어나면 루프를 종료합니다.
        if i > len(numStr) - 1:
            break
