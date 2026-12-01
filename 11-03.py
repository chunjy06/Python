inFp=None
inList=[]
i=0
inFp=open("data1.txt","r",encoding="utf-8")

inList = inFp.readlines()

print(inList)

inFp.close()
