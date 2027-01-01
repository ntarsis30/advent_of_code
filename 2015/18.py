import sys
sys.stdin = open("in.txt")
grid = []
for line in sys.stdin:
    grid.append([x for x in line.strip()])
n,m = len(grid),len(grid[0])

def check(i,j,grid):
    return 0<=i<n and 0<=j<m and grid[i][j]=="#"

def solve(corners,grid):
    for _ in range(100):
        if corners:
            grid[0][0]="#"
            grid[0][-1]="#"
            grid[-1][0]="#"
            grid[-1][-1]="#"
        nex = [["."]*m for i in range(n)]
        for i in range(n):
            for j in range(m):
                count = 0
                for dy in range(-1,2):
                    for dx in range(-1,2):
                        if (dy or dx) and check(i+dy,j+dx,grid):
                            count+=1
                if count == 3 or (count == 2 and grid[i][j]=="#"):
                    nex[i][j]="#"
                else: 
                    nex[i][j]="."

        grid = [x for x in nex]
        if corners:
            grid[0][0]="#"
            grid[0][-1]="#"
            grid[-1][0]="#"
            grid[-1][-1]="#"
    ans = 0
    for i in range(n):
        for j in range(m):
            ans += grid[i][j]=="#"
    print(ans)

solve(False,grid)
solve(True,grid)