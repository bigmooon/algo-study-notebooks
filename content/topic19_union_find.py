"""19. Union-Find(분리집합, Disjoint Set)."""

TOPIC = {
    "id": "19_union_find",
    "title": "19. Union-Find(분리집합, Disjoint Set)",
    "goal_md": (
        "- 각 원소가 부모를 가리키는 트리(포레스트)로 그룹을 표현하는 방식을 이해한다\n"
        "- 경로 압축 + 랭크 합치기로 find/union이 거의 O(1)이 되는 이유를 안다\n"
        "- 카카오 기출 '네트워크' 스타일 문제로 연결 요소 개수를 세어본다"
    ),
    "recap_qa": [
        ("크루스칼 알고리즘에서 새 간선이 사이클을 만드는지 확인할 때 쓰는 자료구조는?",
         "Union-Find", "두 정점의 루트가 같으면 이미 연결되어 있다는 뜻이라 사이클이 됩니다."),
        ("프림 알고리즘에서 다음에 확장할 가장 가벼운 간선을 고를 때 쓰는 자료구조는?",
         "힙", "우선순위 큐(힙)로 항상 가장 가벼운 후보를 O(log n)에 꺼냅니다."),
    ],
    "concept_md": (
        "**Union-Find(분리집합)**는 원소들을 여러 그룹(집합)으로 관리하며 두 연산을 지원합니다.\n\n"
        "- `find(x)`: x가 속한 그룹의 대표(루트)를 반환\n"
        "- `union(x, y)`: x와 y가 속한 두 그룹을 합침\n\n"
        "**최적화 2가지:**\n"
        "1. **경로 압축(path compression)**: `find`를 하면서 지나온 노드들을 모두 루트에 바로 연결\n"
        "2. **랭크(또는 크기) 기준 합치기**: 항상 더 작은/얕은 트리를 큰 트리 밑에 붙여 트리가 한쪽으로 "
        "치우치지 않게 함\n\n"
        "이 두 최적화를 함께 쓰면 find/union은 거의 O(1)(정확히는 역 아커만 함수, 사실상 상수)입니다.\n\n"
        "**언제 쓰나:** 크루스칼의 사이클 판별(18강), 친구/네트워크 그룹 나누기, '두 원소가 같은 그룹인지' "
        "빠르게 확인해야 할 때."
    ),
    "viz_code": (
        "import networkx as nx\n\n"
        "items = [0, 1, 2, 3, 4, 5]\n"
        "uf = UnionFind(items)\n"
        "ops = [(0, 1), (2, 3), (1, 2), (4, 5)]\n\n"
        "def snapshot_graph(uf, items):\n"
        "    G = nx.DiGraph()\n"
        "    G.add_nodes_from(items)\n"
        "    for x in items:\n"
        "        if uf.parent[x] != x:\n"
        "            G.add_edge(x, uf.parent[x])\n"
        "    return G\n\n"
        "pos = nx.spring_layout(nx.complete_graph(items), seed=42)\n"
        "steps = [lambda ax: draw_graph(snapshot_graph(uf, items), pos=pos, title=\"초기 상태: 모두 자기 자신이 부모\", ax=ax)]\n"
        "for a, b in ops:\n"
        "    uf.union(a, b)\n"
        "    G = snapshot_graph(uf, items)\n"
        "    steps.append(lambda ax, G=G, a=a, b=b: draw_graph(G, pos=pos, title=f\"union({a},{b}) 이후\", ax=ax))\n\n"
        "play_steps(steps, ncols=3, figsize_per=(3, 2.6))\n"
    ),
    "core_impl_code": (
        "# utils.structures.UnionFind: 경로 압축 + 랭크 합치기가 이미 구현되어 있습니다.\n"
        "uf = UnionFind(range(6))\n"
        "uf.union(0, 1)\n"
        "uf.union(1, 2)\n"
        "print(uf.connected(0, 2))  # True: 0-1-2가 합쳐졌음\n"
        "print(uf.connected(0, 3))  # False: 아직 그룹이 다름\n\n"
        "# 그룹 개수 세기: 서로 다른 루트의 개수\n"
        "print(len({uf.find(x) for x in range(6)}))\n"
    ),
    "problems": [
        {
            "title": "네트워크",
            "fn_name": "solution_1",
            "statement_md": (
                "컴퓨터 개수 `n`과 연결 정보를 담은 인접행렬 `computers`(`computers[i][j] == 1`이면 i와 j가 "
                "직접 연결)가 주어질 때, 네트워크(연결 요소)의 개수를 반환하세요.\n\n"
                "연결된 두 컴퓨터를 Union-Find로 합친 뒤, 서로 다른 루트의 개수를 세세요.\n\n"
                "- 제한사항: 1 <= n <= 200"
            ),
            "stub": (
                "def solution_1(n, computers):\n"
                "    # TODO: Union-Find로 연결된 컴퓨터를 합치고 네트워크 개수를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((3, [[1, 1, 0], [1, 1, 0], [0, 0, 1]]), 2),
                ((3, [[1, 1, 0], [1, 1, 1], [0, 1, 1]]), 1),
            ],
            "solution_code": (
                "def solution_1(n, computers):\n"
                "    uf = UnionFind(range(n))\n"
                "    for i in range(n):\n"
                "        for j in range(i + 1, n):\n"
                "            if computers[i][j] == 1:\n"
                "                uf.union(i, j)\n"
                "    return len({uf.find(i) for i in range(n)})\n"
            ),
        },
        {
            "title": "같은 그룹인지 확인하기",
            "fn_name": "solution_2",
            "statement_md": (
                "정점 개수 `n`(1번부터), 합칠 쌍의 목록 `unions`, 같은 그룹인지 확인할 질의 목록 `queries`가 "
                "주어질 때, 각 질의에 대해 두 정점이 같은 그룹인지 `True`/`False` 리스트로 반환하세요.\n\n"
                "- 제한사항: 1 <= n <= 100,000"
            ),
            "stub": (
                "def solution_2(n, unions, queries):\n"
                "    # TODO: unions로 그룹을 합친 뒤 각 질의가 같은 그룹인지 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (
                    (4, [(1, 2), (3, 4)], [(1, 2), (1, 3), (3, 4)]),
                    [True, False, True],
                ),
                (
                    (5, [(1, 2), (2, 3), (4, 5)], [(1, 3), (1, 4), (4, 5)]),
                    [True, False, True],
                ),
            ],
            "solution_code": (
                "def solution_2(n, unions, queries):\n"
                "    uf = UnionFind(range(1, n + 1))\n"
                "    for a, b in unions:\n"
                "        uf.union(a, b)\n"
                "    return [uf.connected(a, b) for a, b in queries]\n"
            ),
        },
    ],
}
