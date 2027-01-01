import sys
sys.stdin = open("in.txt")
s = input().strip()
for _ in range(50):
    nex = []
    curr = s[0]
    count = 1
    for i in range(1,len(s)):
        if s[i]==s[i-1]:
            count+=1
        else:
            nex.append(str(count)+str(curr))
            curr = s[i]
            count = 1
    nex.append(str(count)+str(curr))
    s = "".join([i for i in nex])
    if _ == 39:
        print(len(s))
print(len(s))
