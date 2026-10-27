aa=[]
bb=[]
value=0

for i in range(0,100):
    aa.append(value)
    value+=2

for i in range(0,100):
    bb.append(aa[99-i])

for i in range(0,100):
    print("aa[%d]에는 %d,bb[%d]에는 %d기 입력됨." %(i,aa[i],i,bb[i]))
