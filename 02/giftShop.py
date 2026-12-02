import sys, re, os

def partOne(inpu) :
    with open(inpu,'r') as inp :
        for i in inp :
            lid=i[:-1].split(",")
        invid=0
        for r in lid :
            rsp=r.split("-")
            for j in range(int(rsp[0]),int(rsp[1])+1) :
                fh=str(j)[int(len(str(j))/2):]
                sh=str(j)[:int(len(str(j))/2)]
                if fh==sh :
                    invid+=j
    return invid

print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    with open(inpu,'r') as inp :
        for i in inp :
            lid=i[:-1].split(",")
        invid=0
        for r in lid :
            rsp=r.split("-")
            for j in range(int(rsp[0]),int(rsp[1])+1) :
                res=re.findall(r"^(\d+?)\1+$",str(j))
                if res :
                    invid+=j
    return invid


print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


