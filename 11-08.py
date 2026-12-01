inFp, outFp=None,None
inStr=""

inFp = open("data1.txt","r",encoding="utf-8")
outFp = open("out1.txt","w", encoding="utf-8")

inList=inFp.readlines()
for inStr in inList:
    outFp.writelines(inStr)

inFp.close()
outFp.close()
print("파일이 정상적으로 복사되었습니다.")

