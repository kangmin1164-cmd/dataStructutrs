# 코드 10.3: 너비 우선 탐색(인접 리스트 방식)
from queue import Queue                 # queue 모듈의 Queue 사용
def BFS_AL(vtx, aList, s):
    n=len(vtx)
    visited=[False]*n
    Q=Queue()
    Q.put(s)
    visited[s]=True
    while not Q.empty():
        s=Q.get()
        print(vtx[s], end=' ')
        for v in aList[s]:
            if visited[v]==False:
                Q.put(v)
                visited[v]=True


# 코드 10.4: 너비 우선 탐색 테스트 프로그램
vtx = [ 'A','B','C','D','E','F','G','H']
aList = [[ 1, 2 ],      # 'A'의 인접정점 인덱스
         [ 0, 3 ],      # 'B'의 인접정점 인덱스
         [ 0, 3, 4 ],   # 'C'
         [ 1, 2, 5 ],   # 'D'
         [ 2, 6, 7 ],   # 'E'
         [ 3 ],         # 'F'
         [ 4, 7 ],      # 'G'
         [ 4, 6 ] ]     # 'H'

print('BFS_AL(출발:A): ', end="")
BFS_AL(vtx, aList, 0)
print()
