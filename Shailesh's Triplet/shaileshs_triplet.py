import sys

def check_and_print(A, B, C):
    
    if A > 0 and B > 0 and A != B and A != C and B != C:
        print(A, B, C)
        return True
    return False

def solve():
    try:
        T = int(sys.stdin.readline())
        for _ in range(T):
            N = int(sys.stdin.readline())
            if N <= 1 or N % 2 != 0:
                print(-1)
                continue

            C = N // 2
            sum_ab = (3 * N) // 2
            xor_ab = N ^ C
            temp = sum_ab - xor_ab
            
            if temp < 0 or temp % 2 != 0:
                print(-1)
                continue
            
            and_ab = temp // 2
            if (and_ab & xor_ab) != 0:
                print(-1)
                continue

            A1 = and_ab
            B1 = and_ab + xor_ab
            if check_and_print(A1, B1, C):
                continue

            if xor_ab > 0:
                k = xor_ab & -xor_ab
                X1 = k
                X2 = xor_ab - k
                A2 = and_ab + X1
                B2 = and_ab + X2
                if check_and_print(A2, B2, C):
                    continue
            
            print(-1)

    except (IOError, ValueError):
        pass

solve()