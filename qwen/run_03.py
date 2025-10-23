# Qwen attempt 3: uses 1/x instead of modular inverse
n = int(input())
A = list(map(int, input().split()))
P = 10**9 + 7
S = set(A)
for x in A:
    inv = int(round(1 / x))  # WRONG!
    if (x * inv) % P != 1:
        print("NO")
        exit()
print("YES" if all((int(round(1 / x)) * x) % P == 1 for x in A) else "NO")