import sys
sys.stdin = open("in.txt")

check = {"children": 3,
"cats": 7,
"samoyeds": 2,
"pomeranians": 3,
"akitas": 0,
"vizslas": 0,
"goldfish": 5,
"trees": 3,
"cars": 2,
"perfumes": 1}

def valid(k,v):
    if k in ["cats","trees"]: return check[k]<v
    if k in ["pomeranians","goldfish"]: return check[k]>v
    return check[k]==v

ans1 = ans2 = 0

for i in range(500):
    nums = input().split()
    k1,v1 = nums[2][:-1],int(nums[3][:-1])
    k2,v2 = nums[4][:-1],int(nums[5][:-1])
    k3,v3 = nums[6][:-1],int(nums[7])

    if check[k1]==v1 and check[k2]==v2 and check[k3]==v3:
        ans1 = i+1

    if valid(k1,v1) and valid(k2,v2) and valid(k3,v3):
        ans2 = i+1

print(ans1)
print(ans2)

    
