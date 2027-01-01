import sys
sys.stdin = open("in.txt")
s = input().strip()

def valid(s):
    if "i" in s or "o" in s or "l" in s: return False
    found = False
    count = 0
    for i in range(len(s)-2):
        if ord(s[i+2])-ord(s[i+1])==ord(s[i+1])-ord(s[i])==1:
            found = True
    
    i = 0
    while i < len(s)-1:
        if s[i]==s[i+1]:
            i+=2
            count+=1
        else:
            i+=1
    return count >=2 and found

def next(s):
    val = 0
    p = 1
    for i in range(len(s)-1,-1,-1):
        val += p*(ord(s[i])-ord("a"))
        p*=26
    val += 1
    curr = []
    while val:
        curr.append(chr(ord("a")+val%26))
        val//=26
    return "".join(curr[::-1])

def solve(start,count):
    done = 0
    s = start
    while True:
        if valid(s):
            done +=1
            if done == count: return s
        s = next(s)

        
print(solve(s,1))
print(solve(s,2))
