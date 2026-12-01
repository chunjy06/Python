inFp, outFp=None,None
inStr=""

inFp=open("c:/windows/notepad.exe","rb")
outFp = open("notepad2.exe","wb")

while True:
    inStr=inFp.read(1)
    if not inStr:
        break

    outFp.write(inStr)

inFp.close()
outFp.close()
print("이전 파일이 복사되었습니다.")
