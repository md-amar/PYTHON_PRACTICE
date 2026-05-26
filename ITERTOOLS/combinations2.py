from itertools import combinations
N=int(input())
element_letters=input().split()
k=int(input())
total_comb=list(combinations(element_letters,k))
t_length=len(total_comb)
favorable_cases=0
for combo in combinations(element_letters,k):
    if "a" in combo:
        favorable_cases+=1
probability=favorable_cases/t_length        
print(f"{probability:.4f}")