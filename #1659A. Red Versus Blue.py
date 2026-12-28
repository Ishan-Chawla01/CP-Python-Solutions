#Required coding assistance, changed approach... instead of building as I was, between gaps, calculating the Rs that can be put in each gap separately now...
import sys
import math
input=sys.stdin.readline
for _ in range(int(input())):
    n,r,b=map(int,input().split())
    ans=[]
    while b > 0:
        pos=math.ceil(r/(b+1))
        
        ans.append("R"*pos)
        r-=pos
        ans.append("B")
        b-=1
    ans.append("R" * r)
    print("".join(ans))
        