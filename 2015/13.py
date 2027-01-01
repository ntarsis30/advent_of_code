import sys
from itertools import permutations
sys.stdin = open("in.txt")


check = {}

for line in sys.stdin:
    line = line.strip()[:-1].split()
    val = int(line[3])
    if line[2]=="lose": val *= -1
    check[line[0],line[-1]] = val

people = set()
for i in check:
    people.add(i[0])
n = len(people)

def solve():
    ans = 0
    for perm in permutations(people):
        curr = 0
        for i in range(n):
            curr += check[perm[i],perm[(i+1)%n]]+check[perm[(i+1)%n],perm[i]]
        ans = max(ans,curr)
    print(ans)

solve()

for i in people:
    check["me",i] = 0
    check[i,"me"] = 0

people.add("me")
n+=1

solve()
