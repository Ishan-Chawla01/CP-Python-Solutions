#Done after seeing the editorial, very good question
import sys
for _ in range(int(input())):
    n,m=map(int,sys.stdin.readline().split())
    s=[]
    flag="YES"
    for i in range(n):
        s.append(sys.stdin.readline())
    #print(s)
    s.sort()
    for p,q in zip(s,s[1:]):
        for x,y in zip(p,q):
            if x=="." and y=="#":
                flag="NO"
                break
    print(flag)

