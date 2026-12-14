
# 코드 8.14: 최대힙의 삽입 알고리즘         참고 코드: ch08/MaxHeap.py
def heappush(heap, n):
    heap.append(n)
    i = len(heap) - 1
    while i != 1:
        pi = i // 2
        if n <= heap[pi]:
            break
        heap[i] = heap[pi]
        i = pi
    heap[i] = n


# 코드 8.15: 최대힙의 삭제 알고리즘         참고 코드: ch08/MaxHeap.py
def heappop(heap):
    size = len(heap) - 1        # 노드의 개수
    if size == 0:
        return None
    pi = 1                      # 부모노드의 인덱스
    i = 2                       # 자식노드의 인덱스
    root = heap[1]              # 삭제할 루트 노드 (사장)
    last = heap[size]           # 마지막 노드 (사원)

    while i <= size:            # 마지막노드 이전까지
        if i < size and heap[i] < heap[i + 1]:
            i += 1
        if last >= heap[i]:
            break
        heap[pi] = heap[i]
        pi = i
        i *= 2

    heap[pi] = last
    heap.pop()
    return root


if __name__ == "__main__":
    # 코드 8.16: 최대힙 테스트 프로그램
    data = [2, 5, 4, 8, 9, 3, 7, 3]		# 힙에 삽입할 데이터
    heap = [0]
    print("입력: ", data)
    for e in data :			    # 모든 데이터를 힙에 삽입
        heappush(heap, e)
        print("heap: ", heap[1:])

    print("삭제: ", heappop(heap))
    print("heap: ", heap[1:])
    print("삭제: ", heappop(heap))
    print("heap: ", heap[1:])

