from itertools import combinations
string_,int_val=input().split()
k=int(int_val)
sorted_string=sorted(string_)
for r in range(1,k+1):
    for combo in combinations(sorted_string,r):
        print("".join(combo))
        