import sys
from collections import Counter
for _ in range(int(input())):
    n=int(sys.stdin.readline())
    s=list(map(int,sys.stdin.readline().split()))
    c=Counter(s)
    a=list(zip(range(1,n+1),s))
    flag=True
    for key,value in c.items():
        if value<2:
            print(-1)
            flag=False
            break
    if not flag:
        continue
    #print(a) Learnt, that if you only map and not list, your iterator will be used up by something like a counter and will be discarded from the memory.
    for i in range(n-1):
        if a[i][1]==a[i+1][1]:
            a[i],a[i+1]=a[i+1],a[i]
    s=""
    print(*[ele[0] for ele in a]) #* can be used for unpacking this removes TLE as building a string is O(n**2) in python due to strings being immutable
    