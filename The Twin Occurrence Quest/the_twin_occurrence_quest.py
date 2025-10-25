import sys
import bisect

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    
    try:
        nums = list(map(int, data))
    except:
        return

    if len(nums) < 2:
        return

    it = 0
    N = nums[it]; it += 1
    Q = nums[it]; it += 1

    A = nums[it: it + N]
    it += N

    queries = nums[it: it + Q]

    if len(queries) < Q:  
        pass

    out_lines = []
    for X in queries:
        first = bisect.bisect_left(A, X)
        last = bisect.bisect_right(A, X) - 1
        if first < N and A[first] == X:
            out_lines.append(f"{first+1} {last+1}")
        else:
            out_lines.append("-1 -1")

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()