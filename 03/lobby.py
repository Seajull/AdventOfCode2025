import sys, re, os

def partOne(inpu) :
    with open(inpu,'r') as inp :
        jolt=0
        for i in inp :
            m1=max(i[:-2])
            m2=max(i[i.index(m1)+1:-1])
            jolt+=int(str(m1)+str(m2))
    return jolt

print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    with open(inpu,'r') as inp :
        jolt=0
        for i in inp :
            c=11
            i=i[:-1]
            n=""
            while c>0 :
                n+=str(max(i[:-c]))
                i=i[i.index(n[-1])+1:]
                c-=1
            n+=str(max(i))
            jolt+=int(n)
    return jolt

print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


