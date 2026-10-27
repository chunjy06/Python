import random

numbers = []

for num in range(0, 10):
    numbers.append(random.randrange(0, 10))

print("생성된 리스트:", numbers)

for num in range(0, 10):
    if num not in numbers:
        print(f"숫자 {num}는(은) 리스트에 없습니다.")
