import sys
s = ""
lines = []
for line in sys.stdin:
    line = line.strip()
    s+=line
    lines.append(line)

def solve(s):
    n = len(s)
    for d in range(1,n+1):
        poss = []
        for i in range(0,n,d):
            poss.append(s[i:i+d])
        bad = False
        for a in poss:
            if bad: break
            for b in poss:
                for i in range(min(len(a),len(b))):
                    if not (a[i]=="?" or b[i]=="?" or a[i]==b[i]):
                        bad = True
                        break
        if not bad:
            return d

print(sum(solve(i) for i in lines))
print(solve(s))
