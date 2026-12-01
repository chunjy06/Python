outFp=None
outStr=""

outFp = open("data2.txt","w", encoding="utf-8")

while True:
    outStr=input("내용을 입력하세요: ")
    if outStr !="":
        outFp.writelines(outStr + "\n")
    else:
        break

outFp.close()
print("파일이 정상적으로 생성되었습니다.")

