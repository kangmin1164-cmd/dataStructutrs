M = 13                  # 해시 테이블의 크기
table = [None]*M        # 해시 테이블. 모든 항목은 None으로 초기화
def hashFn(key) :     # 해시 함수로는 제산함수 사용
    return key% M

class Node:
    def __init__( self, data, link=None ):
        self.data = data
        self.link = link

# 코드 7.16: 체이닝을 이용한 오버플로 처리
def insert(key) :
    k=hashFn(key)
    n=Node(key)
    n.link=table[k]
    table[k]=n

def search(key) :
    k=hashFn(key)
    n=table[k]
    while n is not None:
        if n.data == key:
            return n.data
        n=n.link
    return None

def delete(key) :
    k=hashFn(key)
    n=table[k]
    before=None
    while n is not None:
        if n.data == key:
            if before == None:
                table[k]=n.link
            else:
                before.link=n.link
            return
        before=n
        n=n.link


#======================================================================
def printTable() :
    for i in range(M):
        n = table[i]
        if n != None :
            print("[%2d] "% i, end='')
            while n is not None :
                print( n.data, end=' ')
                n = n.link
            print()

if __name__ == "__main__":
    data = [45, 27, 88, 9, 71, 60, 46, 38, 24]
    for d in data :
        insert(d)
    printTable()

    print("46탐색-->", search(46))
    print("39탐색-->", search(39))

    print("60삭제-->")
    delete(60)
    print("46삭제-->")
    delete(46)
    printTable()

