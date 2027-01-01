import sys
from itertools import permutations
sys.stdin = open("in.txt")
dist = {}

poss = set()
for line in sys.stdin:
    line = line.split()
    a,b = line[0],line[2]
    if a>b: a,b=b,a
    poss.add(a)
    poss.add(b)
    dist[a,b] = int(line[-1])

poss = list(poss)
small = float("inf")
big = -small
for perm in permutations(poss):
    val = 0
    for i in range(len(perm)-1):
        a,b = perm[i],perm[i+1]
        if a>b: a,b=b,a
        val += dist[a,b]
    small = min(small,val)
    big = max(big,val)
print(small)
print(big)




