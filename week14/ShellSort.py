
def printStep(arr, val) :
    print("  Step %2d = " % val, end='')
    print(arr)

# 코드 12.1: 셸 정렬에 사용되는 삽입정렬 
# gap 만큼 떨어진 요소들을 삽입 정렬. 정렬의 범위는 first에서 last 
def sortGapInsertion(A, first, last, gap) :



# 코드 12.2: 셸 정렬 알고리즘
def shell_sort(A) :



if __name__ == "__main__":
    data = [ 5, 3, 8, 4, 9, 1, 6, 2, 7 ]
    print("Original  :", data)
    shell_sort(data)
    print("Shell     :", data)
