inFp, outFp=None,None
inStr,outStr="",""
i=0
secu=0

secuYN=input("1. 암호화 2. 복호화 중 선택하세요: ")
if secuYN=="1":
    secu=100
elif secuYN=="2":
    secu=-100

inName=input("소스 파일명을 입력해주세요.")
inFp=open(inName,"r", encoding="utf-8")
outName=input("타겟 파일명을 입력해주세요")
outFp = open(outName,"w",encoding="utf-8")

while True:
    inStr=inFp.readline()
    if not inStr:
        break

    outStr=""
    for i in range(0, len(inStr)):
        ch=inStr[i]
        chNum=ord(ch)
        chNum +=secu
        ch2=chr(chNum)
        outStr+=ch2

    outFp.write(outStr)

inFp.close()
outFp.close()
print("%s-->%s로 변환되었습니다." %(inName,outName))
