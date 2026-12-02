import sys, re, os
import itertools 

def partOne(inpu) :
    with open(inpu,'r') as inp :
        mlab=[]
        for i in inp :
            mlab.append(list(i[:-1]))
            print(i[:-1])
    spli=[]
    x=0
    while x<len(mlab) :
        y=0
        while y<len(mlab[x]) :
            if mlab[x][y] == "^" :
                spli.append((x,y))
            if mlab[x][y] == "S" :
                star=(x,y)
            y+=1
        x+=1
    abo=False
    toc=[]
    for s in spli :
        for s2 in spli :
            if s==s2 :
                continue
            if s[1] == s2[1] and s[0]>s[1]:
                toc.append((s,s2))
#    print(toc)
    return 


print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    with open(inpu,'r') as inp :
        pass
    return 

print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


