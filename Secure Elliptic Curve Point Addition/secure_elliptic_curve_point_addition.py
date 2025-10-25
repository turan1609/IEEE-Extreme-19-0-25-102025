import sys

def solve():
    try:
        T_str = sys.stdin.readline()
        if not T_str: return
        T = int(T_str)
        for _ in range(T):
            a, b, p, x1, y1, x2, y2 = map(int, sys.stdin.readline().split())
            s = 0
            if x1 == x2 and (y1 + y2) % p == 0:
                print("POINT_AT_INFINITY")
                continue

            elif x1 == x2 and y1 == y2:
                numerator = (3 * x1 * x1 + a) % p
                denominator = (2 * y1) % p
                inv_denominator = pow(denominator, p - 2, p)
                s = (numerator * inv_denominator) % p

            else:
                numerator = (y2 - y1) % p
                denominator = (x2 - x1) % p
                inv_denominator = pow(denominator, p - 2, p)
                s = (numerator * inv_denominator) % p

            x3 = (s * s - x1 - x2) % p
            y3 = (s * (x1 - x3) - y1) % p
            
            print(x3, y3)

    except (IOError, ValueError):
        pass

solve()