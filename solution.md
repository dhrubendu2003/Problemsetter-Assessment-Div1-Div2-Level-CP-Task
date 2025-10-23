# Efficient Solution Explanation

## Key Observations

1. **Modular Inverses in Prime Field**:  
   Since $ P = 10^9 + 7 $ is prime, every $ x \in [1, P-1] $ has a unique modular inverse $ x^{-1} \in [1, P-1] $, given by $ x^{P-2} \bmod P $.

2. **Self-Inverse Elements**:  
   Solve $ x^2 \equiv 1 \pmod{P} $.  
   This implies $ (x - 1)(x + 1) \equiv 0 \pmod{P} $.  
   Since $ P $ is prime, the only solutions are $ x \equiv 1 $ or $ x \equiv -1 \equiv P-1 \pmod{P} $.  
   So only **1** and **P−1** are self-inverse.

3. **Pairing Rules**:
   - Self-inverse elements must be paired **among themselves**. Hence, their total count must be **even**.
   - For any other element $ x \notin \{1, P-1\} $, its inverse $ y = x^{-1} $ is **distinct** and must also be present in the array.
   - Because all elements are **distinct**, we cannot have two copies of the same number, so each non-self-inverse element must have its unique partner present exactly once.

## Algorithm

1. Read the array and store elements in a set `S` for O(1) lookups.
2. Create a `visited` set to avoid double-processing.
3. Initialize `self_count = 0`.
4. For each `x` in the array:
   - If `x` is already visited, skip.
   - If `x == 1` or `x == P-1`:
     - Increment `self_count`.
     - Mark `x` as visited.
   - Else:
     - Compute `inv = pow(x, P-2, P)`.
     - If `inv` not in `S`, return `"NO"`.
     - If `inv == x` (should not happen for x ∉ {1, P−1}, but safe check), treat as self-inverse.
     - Otherwise, mark both `x` and `inv` as visited.
5. After processing, if `self_count % 2 == 0`, output `"YES"`, else `"NO"`.

## Complexity

- Time: $ O(n \log P) $ due to modular exponentiation (but `pow(x, P-2, P)` is fast in Python with built-in modular exponentiation).
- Space: $ O(n) $ for the set and visited tracking.

Note: Since $ P $ is fixed, we can precompute nothing—just use `pow(x, P-2, P)`.

This easily runs within 2 seconds for $ n \leq 2 \cdot 10^5 $.