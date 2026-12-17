a=list(map(int,input().split()))
def dis(a):
    a=sorted(a)
    count=1
    for i in range(1,len(a)):
        if a[i]!=a[i-1]:
            count=count+1
    return(count)
print(dis(a))
            
