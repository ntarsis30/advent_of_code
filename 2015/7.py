import sys
sys.stdin = open("in.txt")
ans1 = ans2 = 0
lines = []
for line in sys.stdin:
    lines.append(line.strip().split())
check = {}
comps = {line[-1]:line for line in lines}

def dfs(val):
    if val in check:
        return check[val]
    if val.isnumeric():
        return int(val)
    line = comps[val]
    pos = line.index("->")
    if pos == 1:
        check[val]=dfs(line[0])
    elif pos == 2:
        check[val]=2**16-1-dfs(line[1])
    elif line[1]=="AND":
        check[val]=dfs(line[0])&dfs(line[2])
    elif line[1]=="OR":
        check[val]=dfs(line[0])|dfs(line[2])
    elif line[1]=="LSHIFT":
        check[val]=dfs(line[0])<<dfs(line[2])
    elif line[1]=="RSHIFT":
        check[val]=dfs(line[0])>>dfs(line[2])
    return check[val]

for line in lines:
    dfs(line[-1])
print(check["a"])

val = check["a"]
check = {}
check["b"]=val

for line in lines:
    dfs(line[-1])
print(check["a"])

