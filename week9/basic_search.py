
# 코드 7.7: 순차 탐색  알고리즘   
def sequential_search(A, key, low, high) :
    for i in range(low, high+1):
        if A[i] ==key:
            return i
    return None


# 코드 7.8: 이진 탐색  알고리즘(순환 구조)     
def binary_search(A, key, low, high) :
    if (low > high) :				# 종료 조건: 하나 이상의 항목이 있어야 함
        return -1        			# 탐색 실패

    middle = (low + high) // 2
    print(A[middle], end=' ')
    if (key == A[middle]) :	    # 탐색 성공
        return middle
    elif (key<A[middle]) :	# 왼쪽 부분리스트 탐색 
        return binary_search(A, key, low, middle - 1)
    else :						# 오른쪽 부분리스트 탐색 
        return binary_search(A, key, middle + 1, high)


# 코드 7.9: 이진 탐색  알고리즘(반복 구조)    
def binary_search_iter(A, key, low, high) :
    while (low <= high):
        middle=(low+high)//2

        if key == A[middle]:
            return middle
        elif (key>A[middle]):
            low=middle+1
        else:
            high=middle-1
    return -1


# 보간 탐색  알고리즘
def interpolation_search(A, key, low, high) :
    while low <= high and A[low] <= key <= A[high]:
        
        if A[low] == A[high]:
            if A[low] == key:
                return low
            return -1

        # 보간 탐색 위치 계산 공식
        middle = low + ((high - low) * (key - A[low])) // (A[high] - A[low])

        if key == A[middle]:
            return middle
        elif key > A[middle]:
            low = middle + 1
        else:
            high = middle - 1

    return -1


if __name__ == "__main__":
    array = [ 2, 6, 11, 13, 18, 20, 22, 27, 29, 30, 34, 38, 41, 42, 45, 47 ]
    n = len(array)

    print("입력배열 = ", array)
    key = 34
    print("순차탐색 %d: "%key, sequential_search(array, key, 0, n-1))
    print("이진탐색 %d: "%key, binary_search(array, key, 0, n-1))
    print("이진반복 %d: "%key, binary_search_iter(array, key, 0, n-1))
    print("보간탐색 %d: "%key, interpolation_search(array, key, 0, n-1))

    key = 23
    print("순차탐색 %d: "%key, sequential_search(array, key, 0, n-1))
    print("이진탐색 %d: "%key, binary_search(array, key, 0, n-1))
    print("이진반복 %d: "%key, binary_search_iter(array, key, 0, n-1))
    print("보간탐색 %d: "%key, interpolation_search(array, key, 0, n-1))

    array = [ 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 3, 100]
    key = 2
    print("보간탐색 %d: "%key, interpolation_search(array, key, 0, n-1))

