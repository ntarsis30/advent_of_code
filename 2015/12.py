import json

s = json.load(open("in.txt","r"))
def solve(s, no_red):
    if isinstance(s,str):
        return 0
    if isinstance(s,int):
        return int(s)
    for i in s:
        if isinstance(s,dict) and s[i]=="red" and no_red:
            return 0
    ans = 0
    for i in s:
        if isinstance(s,dict):
            ans += solve(s[i],no_red)
        else:
            ans+=solve(i,no_red)
    return ans
print(solve(s,False))
print(solve(s,True))

        
