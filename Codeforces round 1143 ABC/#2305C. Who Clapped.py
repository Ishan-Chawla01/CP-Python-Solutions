#After seeing the editorial
import sys

for _ in range(int(input())):
    n=int(sys.stdin.readline())
    a=list(map(int,sys.stdin.readline().split()))
    ans=0
    if n==1:
        print(1)
        continue
    #Checking for invalid
    for i in range(n-1):
        if abs(a[i]-a[i+1])>1:

            ans=-1
            break
    for i in range(n-1):
        if ans==-1:
             break
        if i==0 and a[i]<=a[1]:
            ans+=1
        
        elif a[i]<=min(a[i-1],a[i+1]):
            ans+=1
    if  ans!=-1 and a[n-1]<=a[n-2]:
                ans+=1
    print(ans)
    
