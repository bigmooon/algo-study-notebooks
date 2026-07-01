"""연결리스트/트리/그래프/Union-Find 공용 자료구조. 여러 노트북에서 재사용한다."""


class Node:
    """단일 연결리스트 노드."""

    def __init__(self, val, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"Node({self.val})"


class TreeNode:
    """이진트리 / BST 노드."""

    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"


def build_linked_list(values):
    """파이썬 리스트 -> 연결리스트 head 반환 (테스트/시각화 편의용)."""
    head = None
    tail = None
    for v in values:
        node = Node(v)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def linked_list_to_list(head):
    """연결리스트 -> 파이썬 리스트 (assert 비교 편의용)."""
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def build_bst(values):
    """정렬 여부 상관없이 값들을 순서대로 삽입해 BST를 만든다."""
    root = None
    for v in values:
        root = _bst_insert(root, v)
    return root


def _bst_insert(root, val):
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = _bst_insert(root.left, val)
    else:
        root.right = _bst_insert(root.right, val)
    return root


class Graph:
    """가중치 없는/있는 그래프를 인접리스트로 관리하는 얇은 래퍼.

    edges: [(u, v)] 또는 [(u, v, weight)] 리스트로 생성.
    """

    def __init__(self, edges=None, directed=False):
        self.adj = {}
        self.directed = directed
        for e in edges or []:
            u, v, w = (e[0], e[1], e[2] if len(e) > 2 else 1)
            self.add_edge(u, v, w)

    def add_edge(self, u, v, w=1):
        self.adj.setdefault(u, []).append((v, w))
        if not self.directed:
            self.adj.setdefault(v, []).append((u, w))
        else:
            self.adj.setdefault(v, [])

    def neighbors(self, u):
        return self.adj.get(u, [])

    def nodes(self):
        return list(self.adj.keys())

    def to_networkx(self):
        import networkx as nx

        G = nx.DiGraph() if self.directed else nx.Graph()
        for u, nbrs in self.adj.items():
            G.add_node(u)
            for v, w in nbrs:
                G.add_edge(u, v, weight=w)
        return G


class UnionFind:
    """경로 압축 + 랭크 합치기를 적용한 분리집합(Union-Find)."""

    def __init__(self, items):
        self.parent = {x: x for x in items}
        self.rank = {x: 0 for x in items}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)
