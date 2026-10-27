inText=""
encrypText, decrypText="",""
key=0

inText = input("문자열을 입력하세요.")
key = int(input("키 값을 입력하세요."))

for ch in inText :
    encrypText += chr(ord(ch)^key)
print("\n 암호화된 문자열 --> ",encrypText)

for ch in encrypText :
    decrypText += chr(ord(ch)^key)
print("\n 복구화된 문자열 --> ",decrypText)
