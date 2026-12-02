import sys, re, os
import itertools 

def partOne(inpu) :
    with open(inpu,'r') as inp :
        line=[]
        for i in inp :
            li=i[:-1].split(" ")
            line.append(list(filter(None,li)))
    ll=len(line[0])
    c=0
    proble=[]
    result=0
    while c<ll :
        p=[]
        for i in line :
            p.append(i[c])
        proble.append(p)
        c+=1
    for k in proble :
        result+=eval(k[-1].join(k[:-1]))
    return result


print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    with open(inpu,'r') as inp :
        line=[]
        for i in inp :
            if "+" not in i :
                line.append(list(i[:-1]))
            else :
                li=i[:-1].split(" ")
                line.append(list(filter(None,li)))
    c=0
    ll=len(line)
    prob=[]
    ln=[]
    while c < len(line[0]) :
        numb=""
        counter=0
        for l in line[:-1] :
            if l[c]==" " :
                counter+=1
                continue
            numb+=l[c]
        if numb :
            ln.append(numb)
        if counter==ll-1:
            prob.append(ln)
            ln=[]
        c+=1
    if ln and ln not in prob:
        prob.append(ln)
    c=0
    result=0
    while c<len(prob):
        result+=eval(line[-1][c].join(prob[c]))
        c+=1

    return result

print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


