# Qwen attempt 1: ignores self-inverse parity
P = 10**9 + 7
n = int(input())
A = list(map(int, input().split()))
S = set(A)
for x in A:
    inv = pow(x, P-2, P)
    if inv not in S:
        print("NO")
        exit()
print("YES" if all((pow(x, P-2, P) in S) for x in A) else "NO")