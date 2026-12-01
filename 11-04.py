inFp=None
inList=[]
i=0
inFp=open("data1.txt","r",encoding="utf-8")

inList = inFp.readlines()
for inStr in inList:
    print(inStr, end="")

inFp.close()
