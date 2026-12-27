import sys
import heapq

def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        print(-2)
        return

    n = int(data[0])
    k = int(data[1])

    # Проверка корректности n и k
    if n < 1 or n > 1_000_000 or k < 1 or k > n:
        print(-2)
        return
    if len(data) < 2 + 2 * n:
        print(-2)
        return

    items = []
    idx = 2
    for _ in range(n):
        w = int(data[idx])
        h = int(data[idx + 1])
        idx += 2
        items.append((h, w))

    # Сортируем по возрастанию высоты
    items.sort()

    # Max-куча из k минимальных ширин (храним отрицательные значения)
    heap = []
    sum_w = 0
    ans = float('inf')

    i = 0
    while i < n:
        cur_h = items[i][0]
        # Добавляем все декорации одинаковой высоты
        while i < n and items[i][0] == cur_h:
            w = items[i][1]
            if len(heap) < k:
                heapq.heappush(heap, -w)
                sum_w += w
            elif w < -heap[0]:
                sum_w += w - (-heap[0])
                heapq.heapreplace(heap, -w)
            i += 1

        if len(heap) == k:
            ans = min(ans, cur_h * sum_w)

    print(ans)

main()