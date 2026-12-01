import sys
from collections import Counter

check = Counter()
for line in sys.stdin: 
    check[int(line)]+=1

nums = [[check[i],i] for i in check]
nums.sort(reverse=True)
print(nums[0][1]*nums[1][1]*nums[2][1])
nums.reverse()
print(nums[0][1]*nums[1][1]*nums[2][1])

