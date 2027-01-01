import sys
sys.stdin = open("in.txt")
s = input().strip()

def update(val,y,x):
    if val == ">": x+=1
    elif val == "<": x-=1
    elif val == "^": y+=1
    else: y-=1
    return y,x

def solve(part2):
    y = x = 0
    y2 = x2 = 0
    ans = set()
    ans.add((0,0))
    for i in range(len(s)):
        if i%2 and part2:
            y2,x2 = update(s[i],y2,x2)
        else:
            y,x = update(s[i],y,x)
        ans.add((y,x))
        ans.add((y2,x2))
    print(len(ans))

solve(False)
solve(True)
