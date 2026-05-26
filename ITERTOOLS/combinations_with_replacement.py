from itertools import combinations_with_replacement
string_,int_k=input().split()
k=int(int_k)
sorted_string=sorted(string_)
for combo in combinations_with_replacement(sorted_string,k):
    print("".join(combo))