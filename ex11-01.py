inFp=None
inStr=""
i=0

inFp=open("data1.txt","r",encoding="utf-8")

while True:
    i+=1
    inStr = inFp.readline()
    if inStr =="":
        break;
    print("%2d: %s"%(i,inStr), end="")

inFp.close()
