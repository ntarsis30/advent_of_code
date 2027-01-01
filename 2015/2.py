import sys
sys.stdin = open("in.txt")
ans1 = ans2 = 0
for line in sys.stdin:
    a,b,c = map(int,line.strip().split("x"))
    ans1 += 2*a*b+2*a*c+2*b*c
    ans1 += a*b*c//max(a,b,c)
    ans2 += a*b*c
    ans2 += 2*(a+b+c-max(a,b,c))
print(ans1)
print(ans2)