import hashlib
import sys
sys.stdin = open("in.txt")
s = input().strip()
val = 1
seen = False
while True:
    curr = s+str(val)
    hashed = hashlib.md5(curr.encode('utf-8')).hexdigest()
    if hashed.startswith("00000"):
        if not seen:
            seen = True
            print(val)
        elif hashed.startswith("000000"):
            print(val)
            break
    val+=1