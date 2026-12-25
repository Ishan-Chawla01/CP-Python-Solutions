import sys

for _ in range(int(input())):
    n,x=map(int,sys.stdin.readline().split())
    a=list(map(int,sys.stdin.readline().split()))
    left_bound=a[0]-x;right_bound=x+a[0];count=0
    for i in range(1,n):
        left_bound=max(left_bound,a[i]-x)
        right_bound=min(right_bound,x+a[i])
        if left_bound>right_bound:
            count+=1
            left_bound=a[i]-x
            right_bound=x+a[i]
    print(count)
