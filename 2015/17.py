import sys
sys.stdin = open("in.txt")
nums = []
for line in sys.stdin:
    nums.append(int(line.strip()))
n = len(nums)
big = 150
dp = [[[0]*(big+1) for i in range(big+1)] for j in range(n+1)]
dp[0][0][0]=1
for k in range(big+1):
    for i in range(1,n+1):
        for j in range(big+1):
            dp[i][j][k]=dp[i-1][j][k]
            if j>=nums[i-1] and k:
                dp[i][j][k]+=dp[i-1][j-nums[i-1]][k-1]
print(sum(dp[-1][-1]))
for k in range(big+1):
    if dp[-1][-1][k]:
        print(dp[-1][-1][k])
        break