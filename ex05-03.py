password = ""
# 1. 변수명 오타 수정 (spacal -> special)
special_chars = "~!@#$^&*-_"

length_ok_12 = False
length_ok_8 = False
upper_ok = False
lower_ok = False
digit_ok = False   # 2. disit_ok -> digit_ok 변수명 통일
special_ok = False

password = input("비밀번호를 입력하세요.: ")

# 3. 12자 이상일 때 length_ok_8도 True가 되어야 '보통' 조건에 걸리지 않음
if len(password) >= 12:
    length_ok_12 = True  # 4. true -> True 대소문자 수정
    length_ok_8 = True
elif len(password) >= 8:
    length_ok_8 = True

for char in password:
    if 'A' <= char <= 'Z':
        upper_ok = True
    elif 'a' <= char <= 'z':
        lower_ok = True
    elif '0' <= char <= '9':
        digit_ok = True
    elif char in special_chars:  # 오타 수정된 변수명 적용
        special_ok = True

# 5. over_ok -> lower_ok 오타 수정 및 '보통' 조건 검증 유연화
if length_ok_12 and upper_ok and lower_ok and digit_ok and special_ok:
    print("비밀번호 수준 : 강력한 비밀번호입니다.")
elif length_ok_8 and ((upper_ok and lower_ok) or (upper_ok and digit_ok) or (lower_ok and digit_ok)):
    print("비밀번호 수준 : 보통 비밀번호입니다.")
else:
    print("비밀번호 수준 : 약한 비밀번호입니다.")
