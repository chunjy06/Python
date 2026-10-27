i,k, guguLine = 0,0, ""

for i in range(2,10,1):
    guguLine += (" #  %d단  #" %i)

print(guguLine)

for i in range(1,10,1):
    guguLine = ""
    for k in range(2,10,1):
        guguLine += str("%2d x%2d =%2d" % (k, i, k*i))
    print(guguLine)
