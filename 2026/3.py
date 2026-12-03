import sys

grid = []
for line in sys.stdin:
    line = line.strip()
    grid.append(line)
n = len(grid)
m = len(grid[0])

part1 = part2 = 0

for i in range(n):
    for j in range(m):
        if grid[i][j]!="#": continue
        for d in range(1,min(n,m)):
            for a in range(d): 
                b = d-a
                if j+b<m and j>=a and i+d<n and 0<=j+b-a<m:
                    if grid[i+a][j+b]=="#" and grid[i+b][j-a]=="#" and grid[i+d][j+b-a]=="#":
                        if not a: part1+=1
                        part2+=1
print(part1)
print(part2)

