import os

inFp=None
inList, instr, fName=[],"",""

fName= input("파일명을 입력하세요 : ")

if os.path.exists(fName):
    inFp=open(fName,"r",encoding="utf-8")

    inList = inFp.readlines()
    for inStr in inList:
        print(inStr, end="")
        
    inFp.close()
else:
    print("%s 파일은 없습니다." % fName)

