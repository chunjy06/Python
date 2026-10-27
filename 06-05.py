hap = 0
num1, num2, num3 = 0, 0, 0

num1 = int(input("시작값을 입력하세요 : "))
num2 = int(input("끝값을 입력하세요 : "))
num3 = int(input("증가값을 입력하세요 : "))

for i in range(num1, num2 + 1, num3):
    hap = hap + i

# %d를 하나 더 추가하여 4개의 변수 자리를 모두 맞춰줍니다.
print("%d에서 %d까지 %d씩 증가시킨 숫자의 합은 : %d" % (num1, num2, num3, hap))
