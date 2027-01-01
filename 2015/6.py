import sys
sys.stdin = open("in.txt")
grid1 = [[0]*1000 for i in range(1000)]
grid2 = [[0]*1000 for i in range(1000)]

for line in sys.stdin:
    line = line.strip().split()
    if line[0] == "toggle":
        line = ["a"]+line
    state = line[1]
    a,b = map(int,line[2].split(","))
    c,d = map(int,line[4].split(","))
    
    for i in range(a,c+1):
        for j in range(b,d+1):
            if "on" in state:
                grid1[i][j]=1
                grid2[i][j]+=1
            elif "off" in state:
                grid1[i][j]=0
                grid2[i][j]=max(0,grid2[i][j]-1)
                

            else:
                grid1[i][j]^=1
                grid2[i][j]+=2

print(sum(x.count(1) for x in grid1))
print(sum(sum(x) for x in grid2))
