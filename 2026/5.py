import sys
sys.setrecursionlimit(10000000)
line = input().strip().split()

poss = set()

def rec(val,num):
    if val>=10000 or val in poss: # if num>3: for part 1
        return
    poss.add(val)
    for i in line:
        if "*" in i:
            rec(val*int(i[2]),num+1)
        elif "/" in i:
            rec(val//int(i[2]),num+1)
        elif len(i)==3:
            rec(int(str(val)+i[1]),num+1)
        elif "-" in i:
            nex = [i[4] if i[1] == c else c for c in str(val)]
            rec(int("".join(nex)),num+1)
        elif "o" in i:
            rec(int(oct(val)[2:]),num+1)
        else:
            rec(val//10,num+1)
rec(0,0)
print(sum(poss))
