import sys
sys.stdin = open("in.txt")
s = input().strip()
print(s.count("(")-s.count(")"))
curr = 0
for i in range(len(s)):
    if s[i]=="(": curr+=1
    else: curr-=1
    if curr == -1:
        print(i+1)
        break