import sys
sys.stdin = open("in.txt")
ans1 = ans2 = 0
vowels = "aeiou"
bad = ["ab","cd","pq","xy"]
for line in sys.stdin:
    line = line.strip()
    count = 0
    times = {}
    seen = seen2 = seen3 = False
    for i in range(len(line)):
        if i and line[i-1]==line[i]: seen = True
        if i>=2 and line[i-2]==line[i]: seen2=True
        if line[i] in vowels: count+=1

        if not i: continue
        val = line[i-1]+line[i]
        if val not in times:
            times[val]=i
        elif i-times[val] > 1: seen3 = True

    if count>=3 and seen and all (i not in line for i in bad): ans1+=1
    if seen2 and seen3: ans2+=1
    
print(ans1)
print(ans2)