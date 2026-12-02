import sys, re, os
import itertools 

def partOne(inpu) :
    with open(inpu,'r') as inp :
        rang=[]
        iid=[]
        c=0
        for i in inp :
            if "-" in i :
                rang.append(range(int(i.split("-")[0]),int(i[:-1].split("-")[1])+1))
            elif i!="\n" :
                iid.append(i)
        for ing in iid :
            for r in rang :
                if int(ing) in r :
                    c+=1
                    break
    return c



print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    with open(inpu,'r') as inp :
        rang=[]
        c=0
        for i in inp :
            if "-" in i :
                lmi=int(i.split("-")[0])
                lma=int(i[:-1].split("-")[1])+1
                rang.append(range(lmi,lma))
        f=False
        while not f :
            rang,f=merger(rang)
        for i in rang :
            c+=len(i)
    return c

def merger(lrang) :
    nrang=[]
    for r1 in lrang : 
        found=False
        x=r1[0]
        y=r1[-1]+1
        for r in lrang :
            if r1==r :
                continue
            lmi=r[0]
            lma=r[-1]+1
            if lmi<=x and lma>=y :
                found=True
                x=lmi
                y=lma
            elif lmi<=x and lma>=x and lma<y: 
                found=True
                x=lmi
            elif lmi>=x and lma<=y : 
                found=True
            elif lmi>=x and lmi<y and lma>=y : 
                y=lma
                found=True
            if found :
                break
        if range(x,y) not in nrang :
            nrang.append(range(x,y))
    if nrang==lrang :
        f=True
    else :
        f=False
    return nrang,f

print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


