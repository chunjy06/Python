hap, i = 0,0

for i in range(1,1001):
    hap += i

    if hap >= 10000:
        break;

print("1~100의 합계를 최초로 10000이 넘게 하는 숫자는 : %d" %i)
