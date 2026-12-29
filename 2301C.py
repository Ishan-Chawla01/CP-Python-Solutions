#not correct for now
import sys
from collections import deque
input=sys.stdin.readline
for _ in range(int(input())):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    a.sort()
    a=deque(a)
    while n>k:
        if a[1]-a[0]>a[-1]-a[-2]:
            a.popleft()
        else:
            a.pop()
        n-=1
    orr=a[0]|a[1]
    andd=a[0]&a[1]
    for i in range(k-1):
        orr=orr|(a[i]|a[i+1])
        andd=andd&(a[i]&a[i+1])
    print(orr-andd)