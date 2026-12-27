import sys
from heapq import heappush, heapreplace

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    k = int(data[1])

    # читаем сразу как пары (h, w) — так сортировка идёт по h
    a = [(int(data[2 + 2*i + 1]), int(data[2 + 2*i])) for i in range(n)]
    a.sort()

    heap = []           # max-куча через отрицание
    sum_w = 0
    ans = 10**30

    i = 0
    while i < n:
        h = a[i][0]
        while i < n and a[i][0] == h:
            w = a[i][1]
            if len(heap) < k:
                heappush(heap, -w)
                sum_w += w
            elif w < -heap[0]:
                sum_w += w + heap[0]
                heapreplace(heap, -w)
            i += 1
        if len(heap) == k:
            cur = h * sum_w
            if cur < ans:
                ans = cur

    sys.stdout.write(str(ans))

main()