i, k = 0, 0

while i < 9:
    # 위쪽 절반 삼각형
    if i < 5:
        k = 0
        while k < 4 - i:
            print('  ', end='')
            k += 1
        k = 0
        while k < i * 2 + 1:
            print('\u2605', end='')
            k += 1
            
    # 아래쪽 절반 역삼각형
    else:
        k = 0
        while k < i - 4:
            print('  ', end='')
            k += 1
        k = 0
        while k < (8 - i) * 2 + 1:
            print('\u2605', end='')
            k += 1

    print()
    i += 1
