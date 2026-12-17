a=list(map(int,input().split()))
def dis(a):
    L=[]
    for i in a:
        if i not in L:
            L.append(i)
    return L
print(dis(a))
