import sys, re, os

def partOne(inpu) :
    cur=50
    tz=0
    with open(inpu,'r') as inp :
        for i in inp :
            if i[0]=="L": 
                cur-=int(i[1:])
                if cur<0 : 
                    cur=(cur%100)
            else :
                cur+=int(i[1:])
                if cur>100 : 
                    cur=(cur%100)
            if cur==0 or cur==100:
                cur=0
                tz+=1
    return tz

print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    cur=50
    tz=0
    with open(inpu,'r') as inp :
        for i in inp :
            c=int(i[1:])
            p=0
            if i[0]=="L" :
                while p<c :
                    cur-=1
                    if cur%100==0 :
                        tz+=1
                    p+=1
            else :
                while p<c :
                    cur+=1
                    if cur%100==0 :
                        tz+=1
                    p+=1
    return tz


print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


