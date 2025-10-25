import sys

def solve():
    
    try:
        line = sys.stdin.readline()
        if not line:
            return
        M = int(line.strip())
    except (IOError, ValueError):
        return

    MOD = 10**9 + 7

    
    ans = [0] * (M + 1)
    diff = [0] * (M + 1)

    if M >= 1:
        ans[1] = 1
        diff[1] = 1

    
    for i in range(2, M + 1):
        
        diff[i] = (diff[i - 1] + i - 1) % MOD
        
        
        ans[i] = (ans[i - 1] + diff[i]) % MOD

    
    result = ' '.join(map(str, ans[1:]))
    print(result)

if __name__ == "__main__":
    solve()