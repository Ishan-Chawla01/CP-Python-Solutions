import sys
for _ in range(int(input())):
    a,d,l,r,k=map(int,sys.stdin.readline().split())
    n=0
    while n<k:
        if  l<=a<=r:
            a=(r+1)
            continue
        n+=1
        if n==k:
            break
        a=d+a
    print(a)
