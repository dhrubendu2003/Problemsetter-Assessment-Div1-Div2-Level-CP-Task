# Modular Inverse Pairing

You are given a prime number $ P = 10^9 + 7 $ and an array $ A $ of $ n $ **distinct** integers, where each $ A_i \in [1, P - 1] $.

Determine whether it is possible to partition the array into $ \frac{n}{2} $ disjoint pairs such that for every pair $ (x, y) $, the following holds:
$$
(x \cdot y) \bmod P = 1
$$

In other words, each pair must consist of two numbers that are **modular inverses modulo $ P $**.

## Input

The first line contains an even integer $ n $ ($ 2 \leq n \leq 2 \cdot 10^5 $).

The second line contains $ n $ distinct integers $ A_1, A_2, \dots, A_n $ ($ 1 \leq A_i \leq P - 1 $).

## Output

Print `"YES"` if such a pairing exists, otherwise print `"NO"`.




## Note

- $ P = 10^9 + 7 $ is a prime.
- The modular inverse of $ x $ modulo $ P $ is the unique integer $ y \in [1, P-1] $ such that $ (x \cdot y) \bmod P = 1 $. It can be computed as $ y = x^{P-2} \bmod P $.
- Note that $ 1 \cdot 1 \equiv 1 \pmod{P} $ and $ (P-1) \cdot (P-1) \equiv 1 \pmod{P} $, so 1 and $ P-1 $ are **self-inverse**.
- All other elements have inverses **different from themselves**.