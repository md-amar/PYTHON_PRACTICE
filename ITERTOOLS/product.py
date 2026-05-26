from collections import product
a=map(int,input().split())
b=map(int,input().split())
result=product(a,b)
print(*result)
