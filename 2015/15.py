import sys
from math import prod
sys.stdin = open("in.txt")
nums = []
for line in sys.stdin:
    line = line.strip().split()
    for i in range(len(line)):
        if "," in line[i]:
            line[i]=line[i][:-1]
    cap,dur,flav,text,cal = int(line[2]),int(line[4]),int(line[6]),int(line[8]),int(line[10])
    nums.append([cap,dur,flav,text,cal])
ans = ans2 = 0

for a in range(101):
    for b in range(101-a):
        for c in range(101-a-b):
            d = 100-a-b-c
            assert min(a,b,c,d)>=0
            assert max(a,b,c,d)<=100
            vals = []
            for i in range(4):
                curr = nums[0][i]*a + nums[1][i]*b + nums[2][i]*c + nums[3][i]*d
                vals.append(max(0,curr))
            calories = nums[0][-1]*a + nums[1][-1]*b + nums[2][-1]*c + nums[3][-1]*d
            ans = max(ans,prod(vals))
            if calories == 500:
                ans2 = max(ans2,prod(vals))
            
print(ans)
print(ans2)
