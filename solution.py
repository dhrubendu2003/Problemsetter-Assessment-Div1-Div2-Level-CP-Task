P = 10**9 + 7

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    A = list(map(int, data[1:1+n]))
    
    S = set(A)
    visited = set()
    self_count = 0

    for x in A:
        if x in visited:
            continue
        if x == 1 or x == P - 1:
            self_count += 1
            visited.add(x)
        else:
            inv = pow(x, P - 2, P)
            if inv not in S:
                print("NO")
                return
            if inv == x:
                # Should not occur for prime P > 2 and x not in {1, P-1}, but safe
                self_count += 1
                visited.add(x)
            else:
                if inv in visited:
                    # Already processed as partner of someone else
                    print("NO")
                    return
                visited.add(x)
                visited.add(inv)
    
    print("YES" if self_count % 2 == 0 else "NO")

if __name__ == "__main__":
    main()