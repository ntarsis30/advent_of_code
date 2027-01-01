import sys
sys.stdin = open("in.txt")
ans1 = ans2 = 0
for line in sys.stdin:
    line = line.rstrip()
    val = 0
    stack = []
    for i in line:
        stack.append(i)
        if len(stack)>=2 and stack[-2]=="\\":
            if stack[-1]in ["\\","\""]:
                val+=1
            elif stack[-1] == "x":
                val+=3
            stack.pop()
            stack.pop()
    val+=2
    ans1+=val
    ans2 +=2+line.count("\"")+line.count("\\")
     
print(ans1)
print(ans2)