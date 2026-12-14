# 코드 10.5: 딕셔너리와 집합으로 표현된 그래프의 깊이우선탐색
def DFS2(graph, v, visited):
    if v not in visited:
        visited.add(v)
        print(v, end=' ')
        nbr = graph[v]-visited
        for u in nbr:
            DFS2(graph, u, visited)

# 코드 10.6: DFS2 테스트 프로그램
mygraph = { "A" : {"B","C"},
            "B" : {"A", "D"},
            "C" : {"A", "D", "E"},
            "D" : {"B", "C", "F"},
            "E" : {"C", "G", "H"},
            "F" : {"D"},
            "G" : {"E", "H"},
            "H" : {"E", "G"}
          }

print('DFS2(출발:A) : ', end="")
DFS2(mygraph, "A", set())
print()
