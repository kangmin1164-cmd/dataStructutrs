# 코드 10.1: 깊이 우선 탐색(인접행렬 방식)
def DFS(vtx, adj, s, visited) :
    print(vtx[s], end=' ')
    visited[s]=True

    for v in range(len(vtx)):
        if adj[s][v]!=0:
            if visited[v]==False:
                DFS(vtx,adj,v,visited)


# 코드 10.2: 깊이 우선 탐색 테스트 프로그램
vtx =  ['A', 'B','C','D','E','F','G','H']
edge = [ [  0,  1,  1,  0,  0,  0,  0,  0],
         [  1,  0,  0,  1,  0,  0,  0,  0],
         [  1,  0,  0,  1,  1,  0,  0,  0],
         [  0,  1,  1,  0,  0,  1,  0,  0],
         [  0,  0,  1,  0,  0,  0,  1,  1],
         [  0,  0,  0,  1,  0,  0,  0,  0],
         [  0,  0,  0,  0,  1,  0,  0,  1],
         [  0,  0,  0,  0,  1,  0,  1,  0] ]

print('DFS(출발:A) : ', end="")
DFS(vtx, edge, 0, [False]*len(vtx))
print()

