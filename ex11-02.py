inFp, outFp=None,None
inStr=""
Sfname,DfName="",""

SfName=input("소스 파일명을 입력해주세요.")
inFp = open(SfName,"r",encoding="utf-8")
TfName=input("타겟 파일명을 입력해주세요.")
outFp = open("out1.txt","w", encoding="utf-8")

inList=inFp.readlines()
for inStr in inList:
    outFp.writelines(inStr)

inFp.close()
outFp.close()
print("파일이 정상적으로 복사되었습니다.")

