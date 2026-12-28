import sys
for _ in range(int(input())):
    n,k=map(int,sys.stdin.readline().split())
    a=sys.stdin.readline()
    #print(a)
    curr=a[0:k].count("W") #First to count the number of Ws in initial k items NOTE: Count works on strings, lists and tuples
    best=curr
    for right in range(k,n): #Second to iterate over the remaining strings and all possible contiguous sections to determine the best one
        if a[right]=="W":
            curr+=1
        if a[right-k]=="W":
            curr-=1
        best=min(best,curr)
    print(best)
