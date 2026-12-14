
# 코드 8.1: 이진트리를 위한 노드 클래스
class TNode:
    def __init__ (self, elem, left, right):
        self.data = elem 
        self.left = left
        self.right = right

    def isLeaf(self):
        return self.left is None and self.right is None

# 코드 8.2: 이진트리의 전위순회
def preorder(n) :
    if n is not None:
        print(n.data, end=' ')
        preorder(n.left)
        preorder(n.right)


# 코드 8.3: 이진트리의 중위순회
def inorder(n) :
    if n is not None:
        inorder(n.left)
        print(n.data, end=' ')
        inorder(n.right)


# 코드 8.4: 이진트리의 후위순회
def postorder(n) :
    if n is not None:
        postorder(n.left)
        postorder(n.right)
        print(n.data, end=' ')

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
# 코드 8.5: 이진트리의 레벨순회
from week6.CircularQueue import CircularQueue

def levelorder(root) :
    queue = CircularQueue()
    queue.enqueue(root)
    while not queue.isEmpty() :
        n = queue.dequeue()
        if n is not None :
            print(n.data, end=' ')
            queue.enqueue(n.left)
            queue.enqueue(n.right)

# 코드 8.6: 이진트리의 노드 수 계산
def count_node(n) :
    if n is None:
        return 0
    else:
        return 1+count_node(n.left)+count_node(n.right)

# 코드 8.7: 이진트리의 단말노드 수 계산      
def count_leaf(n) :
    if n is None:
        return 0
    elif n.left is None and n.right is None:
        return 1
    else:
        return count_leaf(n.left)+count_leaf(n.right)

# 코드 8.8: 이진트리의 트리의 높이 계산
def calc_height(n) :
    if n is None : return 0
    hLeft = calc_height(n.left)
    hRight = calc_height(n.right)
    if (hLeft > hRight) : return hLeft + 1
    else: return hRight + 1


# 코드 8.9: 이진 트리 연산 테스트 프로그램 (수식 트리 버전 연습문제)
if __name__ == "__main__":
    print("\n======= 이진트리 테스트 ===================================")
    # 1. 가장 아래쪽 단말 노드부터 생성
    a = TNode('A', None, None)
    b = TNode('B', None, None)
    c = TNode('C', None, None)
    d = TNode('D', None, None)
    e = TNode('E', None, None)

    # 2. 아래에서 위로 부모 노드(연산자) 연결
    div = TNode('/', a, b)          # A / B
    mul1 = TNode('*', div, c)       # (A / B) * C
    mul2 = TNode('*', mul1, d)      # ((A / B) * C) * D
    root = TNode('+', mul2, e)      # (((A / B) * C) * D) + E

    # 3. 순회 및 연산 결과 출력
    print('\n   In-Order : ', end='')
    inorder(root)
    print('\n  Pre-Order : ', end='')
    preorder(root)
    print('\n Post-Order : ', end='')
    postorder(root)
    print('\nLevel-Order : ', end='')
    levelorder(root)
    print()

    print(" 노드의 개수 = %d개" % count_node(root))
    print(" 단말의 개수 = %d개" % count_leaf(root))
    print(" 트리의 높이 = %d" % calc_height(root))
