import sys, re, os
import itertools 

def partOne(inpu) :
    with open(inpu,'r') as inp :
        diag=[]
        count=0
        for i in inp :
            diag.append(list(i[:-1]))
        x1=0
        while x1<len(diag) :
            y1=0
            while y1<len(diag[0]):
                if getVoisin((x1,y1),diag)<4 and diag[x1][y1]=="@":
                    count+=1
                y1+=1
            x1+=1
    return count

def getVoisin(coord,diag) :
    x=coord[0]
    y=coord[1]
    voisin=list(itertools.product(range(x-1, x+2), range(y-1, y+2))) 
    voisin.remove((x,y))
    lv=[]
    for v in voisin :
        if "-" in str(v) or v[0]>=len(diag) or v[1]>=len(diag[0]):
            continue
        elif diag[v[0]][v[1]]=="@" :
            lv.append(v)
    return len(lv)





print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    with open(inpu,'r') as inp :
        diag=[]
        count=0
        for i in inp :
            diag.append(list(i[:-1]))
        toremove=[]
        while True :
            for c in toremove :
                diag[c[0]][c[1]]="."
            toremove=[]
            x1=0
            while x1<len(diag) :
                y1=0
                while y1<len(diag[0]):
                    if getVoisin((x1,y1),diag)<4 and diag[x1][y1]=="@":
                        count+=1
                        toremove.append((x1,y1))
                    y1+=1
                x1+=1
            if not toremove :
                break 

    return count

print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


