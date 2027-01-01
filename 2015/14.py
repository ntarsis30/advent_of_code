import sys
sys.stdin = open("in.txt")

time = 2503
ans = 0

nums = []
for line in sys.stdin:
    line = line.strip().split()
    speed,time1,time2 = int(line[3]),int(line[6]),int(line[-2])
    total = time1+time2
    curr = (time//total)*(speed*time1)
    curr += speed*min(time1,time%total)
    ans = max(ans,curr)
    nums.append([speed,time1,time2])
print(ans)

points = [0]*len(nums)
pos = [0]*len(nums)

for t in range(time):
    for i in range(len(nums)):
        if t%(nums[i][1]+nums[i][2]) < nums[i][1]:
            pos[i]+=nums[i][0]
    big = max(pos)
    for i in range(len(nums)):
        if pos[i]==big:
            points[i]+=1
    
print(max(points))
