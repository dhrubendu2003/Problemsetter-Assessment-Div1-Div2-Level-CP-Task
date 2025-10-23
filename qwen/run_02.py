# Qwen attempt 2: assumes 1 and P-1 must pair together
P = 10**9 + 7
n = int(input())
A = list(map(int, input().split()))
from collections import Counter
cnt = Counter(A)
if cnt[1] != cnt[P-1]:
    print("NO")
    exit()
# ... rest ignored
print("YES") 