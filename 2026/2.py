from collections import Counter
s = input().strip()
c = "roygbv"

def part_1():
    ans = curr = 0
    for i in s:
        pos = c.index(i)
        val = (pos-curr+5)%6 + 1
        ans += val
        curr = pos
    print(ans)

def part_2():
    ans = 0
    check = Counter(s)
    for i in c:
        ans += 6*check[i] - (i!="r")
    print(ans)

part_1()
part_2()