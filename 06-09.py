i, hap = 1, 0

while i < 11:
    hap += i
    i += 1  # ◀ =+ 가 아니라 += 로 수정해야 합니다.

print("1에서 10까지 합은 : %d " % hap)
