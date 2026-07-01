"""18. 최소 신장 트리(MST) — 크루스칼, 프림."""

TOPIC = {
    "id": "18_mst",
    "title": "18. 최소 신장 트리(MST) — 크루스칼(Kruskal), 프림(Prim)",
    "goal_md": (
        "- 신장 트리(모든 정점을 연결하는 트리)와 그중 비용이 최소인 MST의 개념을 이해한다\n"
        "- 크루스칼이 간선을 가중치 순으로 보며 사이클을 걸러내는 과정을 그림으로 확인한다\n"
        "- 크루스칼(Union-Find)과 프림(힙) 두 구현으로 같은 MST 비용을 구해본다"
    ),
    "recap_qa": [
        ("음수 가중치가 있는 그래프의 최단 경로를 구할 때 다익스트라 대신 무엇을 써야 하나요?",
         "벨만-포드", "벨만-포드는 음수 가중치를 허용하고 음수 사이클도 탐지할 수 있습니다."),
        ("힙을 사용한 다익스트라의 시간복잡도는?", "O(E log V)", "간선마다 힙 연산이 최대 한 번씩 일어납니다."),
    ],
    "concept_md": (
        "**신장 트리(Spanning Tree)**는 그래프의 모든 정점을 포함하면서 사이클이 없는 부분 그래프(트리)입니다. "
        "**최소 신장 트리(MST)**는 그중 간선 가중치의 합이 최소인 신장 트리입니다.\n\n"
        "**크루스칼**: 모든 간선을 가중치 오름차순으로 정렬한 뒤, 사이클을 만들지 않는 간선만 하나씩 "
        "선택합니다. 사이클 여부는 **Union-Find(19강)**로 O(거의 상수)에 확인합니다. 전체 O(E log E).\n\n"
        "**프림**: 한 정점에서 시작해, 이미 포함된 정점들과 연결된 간선 중 **가장 가벼운 간선**을 힙으로 "
        "골라 트리를 넓혀갑니다. 전체 O(E log V).\n\n"
        "**언제 쓰나:** 모든 지점을 최소 비용으로 연결해야 하는 네트워크/도로망 설계 문제. 간선이 적으면 "
        "크루스칼, 정점 기준으로 확장하는 게 자연스러우면 프림이 흔히 선택됩니다."
    ),
    "viz_code": (
        "import networkx as nx\n\n"
        "edges = [(\"A\", \"B\", 4), (\"A\", \"C\", 1), (\"B\", \"C\", 2), (\"B\", \"D\", 5), (\"C\", \"D\", 8),\n"
        "         (\"C\", \"E\", 10), (\"D\", \"E\", 2), (\"D\", \"F\", 6), (\"E\", \"F\", 3)]\n"
        "edges_sorted = sorted(edges, key=lambda e: e[2])\n\n"
        "parent = {}\n"
        "def find(x):\n"
        "    parent.setdefault(x, x)\n"
        "    while parent[x] != x:\n"
        "        x = parent[x]\n"
        "    return x\n\n"
        "def union(x, y):\n"
        "    rx, ry = find(x), find(y)\n"
        "    if rx == ry:\n"
        "        return False\n"
        "    parent[rx] = ry\n"
        "    return True\n\n"
        "G = nx.Graph()\n"
        "for u, v, w in edges:\n"
        "    G.add_edge(u, v, weight=w)\n"
        "pos = nx.spring_layout(G, seed=42)\n\n"
        "mst_edges = []\n"
        "total_weight = 0\n"
        "steps = []\n"
        "for u, v, w in edges_sorted:\n"
        "    added = union(u, v)\n"
        "    snapshot = list(mst_edges)\n"
        "    if added:\n"
        "        mst_edges.append((u, v))\n"
        "        total_weight += w\n\n"
        "    def draw(ax, snapshot=snapshot, u=u, v=v, w=w, added=added):\n"
        "        colors = []\n"
        "        for e in G.edges():\n"
        "            if e in snapshot or (e[1], e[0]) in snapshot:\n"
        "                colors.append(\"#2ca02c\")\n"
        "            elif e == (u, v) or e == (v, u):\n"
        "                colors.append(\"#2ca02c\" if added else \"#d62728\")\n"
        "            else:\n"
        "                colors.append(\"#dddddd\")\n"
        "        nx.draw_networkx_edges(G, pos, ax=ax, edge_color=colors, width=2)\n"
        "        nx.draw_networkx_nodes(G, pos, ax=ax, node_color=\"#9ecae1\", node_size=600, edgecolors=\"black\")\n"
        "        nx.draw_networkx_labels(G, pos, ax=ax, font_weight=\"bold\")\n"
        "        ax.set_title(f\"({u}-{v}, w={w}) {'선택' if added else '스킵(사이클)'}\")\n"
        "        ax.axis(\"off\")\n\n"
        "    steps.append(draw)\n\n"
        "print(\"MST 간선:\", mst_edges, \"총 가중치:\", total_weight)\n"
        "play_steps(steps, ncols=3, figsize_per=(3.2, 2.8))\n"
    ),
    "core_impl_code": (
        "def kruskal_mst(n, edges):\n"
        "    \"\"\"Union-Find로 사이클을 걸러내며 가벼운 간선부터 선택. O(E log E)\"\"\"\n"
        "    uf = UnionFind(range(n))\n"
        "    total, count = 0, 0\n"
        "    for u, v, w in sorted(edges, key=lambda e: e[2]):\n"
        "        if uf.union(u, v):\n"
        "            total += w\n"
        "            count += 1\n"
        "    return total if count == n - 1 else None\n\n\n"
        "def prim_mst(adj, n, start=0):\n"
        "    \"\"\"힙으로 가장 가벼운 확장 간선을 선택. O(E log V)\"\"\"\n"
        "    import heapq\n"
        "    visited = {start}\n"
        "    pq = [(w, v) for v, w in adj[start]]\n"
        "    heapq.heapify(pq)\n"
        "    total = 0\n"
        "    while pq and len(visited) < n:\n"
        "        w, v = heapq.heappop(pq)\n"
        "        if v in visited:\n"
        "            continue\n"
        "        visited.add(v)\n"
        "        total += w\n"
        "        for nv, nw in adj[v]:\n"
        "            if nv not in visited:\n"
        "                heapq.heappush(pq, (nw, nv))\n"
        "    return total\n\n\n"
        "print(kruskal_mst(4, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (0, 3, 4)]))\n"
    ),
    "problems": [
        {
            "title": "크루스칼로 MST 비용 구하기",
            "fn_name": "solution_1",
            "statement_md": (
                "정점 개수 `n`(0-indexed)과 무방향 가중치 간선 리스트 `edges`(각 원소 `(u, v, w)`)가 주어질 "
                "때(그래프는 연결되어 있음이 보장됨), 최소 신장 트리의 총 비용을 반환하세요.\n\n"
                "간선을 가중치 순으로 정렬하고, Union-Find로 사이클이 생기지 않는 간선만 더하세요.\n\n"
                "- 제한사항: 1 <= n <= 1,000"
            ),
            "stub": (
                "def solution_1(n, edges):\n"
                "    # TODO: 크루스칼(Union-Find)로 MST 총 비용을 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((4, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (0, 3, 4), (0, 2, 5)]), 6),
                ((3, [(0, 1, 5), (1, 2, 3), (0, 2, 1)]), 4),
                ((1, []), 0),
            ],
            "solution_code": (
                "def solution_1(n, edges):\n"
                "    uf = UnionFind(range(n))\n"
                "    total, count = 0, 0\n"
                "    for u, v, w in sorted(edges, key=lambda e: e[2]):\n"
                "        if uf.union(u, v):\n"
                "            total += w\n"
                "            count += 1\n"
                "    return total\n"
            ),
        },
        {
            "title": "프림으로 MST 비용 구하기",
            "fn_name": "solution_2",
            "statement_md": (
                "위와 같은 입력(`n`, `edges`)에 시작 정점 `start`가 추가로 주어질 때, 이번엔 **프림 "
                "알고리즘**으로 최소 신장 트리의 총 비용을 반환하세요. (크루스칼과 같은 값이 나와야 합니다.)\n\n"
                "- 제한사항: 1 <= n <= 1,000"
            ),
            "stub": (
                "import heapq\n\n\n"
                "def solution_2(n, edges, start):\n"
                "    # TODO: 프림(힙)으로 MST 총 비용을 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((4, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (0, 3, 4), (0, 2, 5)], 0), 6),
                ((3, [(0, 1, 5), (1, 2, 3), (0, 2, 1)], 0), 4),
                ((1, [], 0), 0),
            ],
            "solution_code": (
                "import heapq\n\n\n"
                "def solution_2(n, edges, start):\n"
                "    adj = {i: [] for i in range(n)}\n"
                "    for u, v, w in edges:\n"
                "        adj[u].append((v, w))\n"
                "        adj[v].append((u, w))\n"
                "    visited = {start}\n"
                "    pq = [(w, v) for v, w in adj[start]]\n"
                "    heapq.heapify(pq)\n"
                "    total = 0\n"
                "    while pq and len(visited) < n:\n"
                "        w, v = heapq.heappop(pq)\n"
                "        if v in visited:\n"
                "            continue\n"
                "        visited.add(v)\n"
                "        total += w\n"
                "        for nv, nw in adj[v]:\n"
                "            if nv not in visited:\n"
                "                heapq.heappush(pq, (nw, nv))\n"
                "    return total\n"
            ),
        },
    ],
}
