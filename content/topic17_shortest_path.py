"""17. 최단 경로(Shortest Path) — 다익스트라, 벨만-포드."""

TOPIC = {
    "id": "17_shortest_path",
    "title": "17. 최단 경로 — 다익스트라(Dijkstra), 벨만-포드(Bellman-Ford)",
    "goal_md": (
        "- 힙(11강)을 이용한 다익스트라가 최단 거리를 확정해가는 과정을 그림으로 확인한다\n"
        "- 음수 간선이 있을 때는 다익스트라 대신 벨만-포드를 써야 하는 이유를 이해한다\n"
        "- 카카오 기출 '배달' 스타일 문제로 다익스트라를 연습한다"
    ),
    "recap_qa": [
        ("회의실 배정 문제에서 그리디로 정렬하는 기준은 시작 시각과 끝나는 시각 중 무엇인가요?",
         "끝나는 시각", "끝나는 시각이 빠른 회의부터 선택해야 남은 시간을 최대로 활용할 수 있습니다."),
        ("동전 단위가 1, 3, 4처럼 임의로 주어질 때 최소 동전 개수를 정확히 구하려면 그리디 대신 무엇을 써야 하나요?",
         "DP", "그리디는 이런 경우 최적해를 보장하지 못해 다이나믹 프로그래밍이 필요합니다."),
    ],
    "concept_md": (
        "**다익스트라**는 '아직 확정 안 된 노드 중 거리가 가장 짧은 노드'를 힙에서 꺼내 확정하고, 그 노드를 "
        "거쳐 갈 때 더 가까워지는 이웃의 거리를 갱신하는 과정을 반복합니다. **음수 가중치가 없는** 그래프에서 "
        "단일 출발점 최단 거리를 O(E log V)에 구합니다.\n\n"
        "**벨만-포드**는 모든 간선을 V-1번 반복해서 완화(relax)합니다. 다익스트라보다 느리지만(O(VE)) "
        "**음수 가중치를 허용**하고, V번째 반복에서도 갱신이 일어나면 **음수 사이클**이 있다는 것을 "
        "탐지할 수 있습니다.\n\n"
        "| | 음수 가중치 | 시간복잡도 |\n"
        "|---|---|---|\n"
        "| 다익스트라 | 불가 | O(E log V) (힙 사용) |\n"
        "| 벨만-포드 | 가능 (음수 사이클 탐지) | O(VE) |\n\n"
        "**언제 쓰나:** 가중치가 모두 0 이상이면 다익스트라, 음수가 있으면(혹은 있을 수 있으면) 벨만-포드."
    ),
    "viz_code": (
        "import heapq\n"
        "import networkx as nx\n\n"
        "edges = [(\"A\", \"B\", 4), (\"A\", \"C\", 1), (\"C\", \"B\", 2), (\"B\", \"D\", 5), (\"C\", \"D\", 8), (\"D\", \"E\", 3), (\"B\", \"E\", 6)]\n"
        "g = Graph(edges, directed=False)\n"
        "G = g.to_networkx()\n"
        "pos = nx.spring_layout(G, seed=42)\n\n"
        "dist = {n: float(\"inf\") for n in g.nodes()}\n"
        "dist[\"A\"] = 0\n"
        "pq = [(0, \"A\")]\n"
        "visited = set()\n"
        "steps = []\n\n"
        "while pq:\n"
        "    d, u = heapq.heappop(pq)\n"
        "    if u in visited:\n"
        "        continue\n"
        "    visited.add(u)\n"
        "    steps.append(lambda ax, v=set(visited), c=u, dd=dict(dist): draw_graph(G, visited=v, current=c, pos=pos, title=f\"확정: {c} (dist={dd[c]})\", ax=ax))\n"
        "    for v, w in g.neighbors(u):\n"
        "        if dist[u] + w < dist[v]:\n"
        "            dist[v] = dist[u] + w\n"
        "            heapq.heappush(pq, (dist[v], v))\n\n"
        "print(\"최단 거리:\", dist)\n"
        "play_steps(steps, ncols=3, figsize_per=(3, 2.6))\n"
    ),
    "core_impl_code": (
        "import heapq\n\n\n"
        "def dijkstra(g, start):\n"
        "    \"\"\"음수 가중치 없는 그래프의 단일 출발점 최단 거리. O(E log V)\"\"\"\n"
        "    dist = {n: float(\"inf\") for n in g.nodes()}\n"
        "    dist[start] = 0\n"
        "    pq = [(0, start)]\n"
        "    visited = set()\n"
        "    while pq:\n"
        "        d, u = heapq.heappop(pq)\n"
        "        if u in visited:\n"
        "            continue\n"
        "        visited.add(u)\n"
        "        for v, w in g.neighbors(u):\n"
        "            nd = d + w\n"
        "            if nd < dist[v]:\n"
        "                dist[v] = nd\n"
        "                heapq.heappush(pq, (nd, v))\n"
        "    return dist\n\n\n"
        "def bellman_ford(n, edges, start):\n"
        "    \"\"\"음수 가중치를 허용하는 최단 거리, 음수 사이클이면 None. O(VE)\"\"\"\n"
        "    dist = [float(\"inf\")] * n\n"
        "    dist[start] = 0\n"
        "    for _ in range(n - 1):\n"
        "        for u, v, w in edges:\n"
        "            if dist[u] != float(\"inf\") and dist[u] + w < dist[v]:\n"
        "                dist[v] = dist[u] + w\n"
        "    for u, v, w in edges:\n"
        "        if dist[u] != float(\"inf\") and dist[u] + w < dist[v]:\n"
        "            return None\n"
        "    return dist\n\n\n"
        "g = Graph([(\"A\", \"B\", 4), (\"A\", \"C\", 1), (\"C\", \"B\", 2)], directed=False)\n"
        "print(dijkstra(g, \"A\"))\n"
    ),
    "problems": [
        {
            "title": "다익스트라로 최단 거리 구하기",
            "fn_name": "solution_1",
            "statement_md": (
                "정점 개수 `n`(0-indexed), 방향 가중치 간선 리스트 `edges`(각 원소 `(u, v, w)`, w >= 0), "
                "시작 정점 `start`가 주어질 때 모든 정점까지의 최단 거리를 리스트로 반환하세요. 도달 "
                "불가능한 정점은 `-1`로 표시하세요.\n\n"
                "- 제한사항: 1 <= n <= 1,000, 0 <= w <= 1,000"
            ),
            "stub": (
                "import heapq\n\n\n"
                "def solution_1(n, edges, start):\n"
                "    # TODO: 힙 기반 다익스트라로 최단 거리 리스트를 반환하세요 (도달 불가는 -1).\n"
                "    pass\n"
            ),
            "cases": [
                (
                    (5, [(0, 1, 2), (0, 2, 5), (1, 2, 1), (1, 3, 7), (2, 3, 3), (3, 4, 1)], 0),
                    [0, 2, 3, 6, 7],
                ),
                ((3, [(0, 1, 4)], 0), [0, 4, -1]),
                ((1, [], 0), [0]),
            ],
            "solution_code": (
                "import heapq\n\n\n"
                "def solution_1(n, edges, start):\n"
                "    adj = {i: [] for i in range(n)}\n"
                "    for u, v, w in edges:\n"
                "        adj[u].append((v, w))\n"
                "    dist = [float(\"inf\")] * n\n"
                "    dist[start] = 0\n"
                "    pq = [(0, start)]\n"
                "    visited = set()\n"
                "    while pq:\n"
                "        d, u = heapq.heappop(pq)\n"
                "        if u in visited:\n"
                "            continue\n"
                "        visited.add(u)\n"
                "        for v, w in adj[u]:\n"
                "            nd = d + w\n"
                "            if nd < dist[v]:\n"
                "                dist[v] = nd\n"
                "                heapq.heappush(pq, (nd, v))\n"
                "    return [d if d != float(\"inf\") else -1 for d in dist]\n"
            ),
        },
        {
            "title": "배달",
            "fn_name": "solution_2",
            "statement_md": (
                "마을 `n`개(1번부터), 양방향 도로 리스트 `road`(각 원소 `[a, b, time]`), 배달 가능 시간 `K`가 "
                "주어집니다. 1번 마을에서 출발해 `K` 시간 이내에 배달 가능한 마을의 개수(1번 마을 포함)를 "
                "반환하세요.\n\n"
                "1번 마을을 시작점으로 다익스트라를 돌려 각 마을까지의 최단 시간을 구하고, `K` 이하인 "
                "마을 수를 세세요.\n\n"
                "- 제한사항: 1 <= n <= 50, 1 <= K <= 500,000"
            ),
            "stub": (
                "import heapq\n\n\n"
                "def solution_2(n, road, K):\n"
                "    # TODO: 1번 마을에서 다익스트라로 각 마을까지 최단 시간을 구하고 K 이하인 마을 수를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (
                    (5, [[1, 2, 1], [2, 3, 3], [5, 2, 2], [1, 4, 2], [5, 3, 1], [5, 4, 2]], 3),
                    4,
                ),
                ((1, [], 1), 1),
            ],
            "solution_code": (
                "import heapq\n\n\n"
                "def solution_2(n, road, K):\n"
                "    adj = {i: [] for i in range(1, n + 1)}\n"
                "    for a, b, t in road:\n"
                "        adj[a].append((b, t))\n"
                "        adj[b].append((a, t))\n"
                "    dist = {i: float(\"inf\") for i in range(1, n + 1)}\n"
                "    dist[1] = 0\n"
                "    pq = [(0, 1)]\n"
                "    visited = set()\n"
                "    while pq:\n"
                "        d, u = heapq.heappop(pq)\n"
                "        if u in visited:\n"
                "            continue\n"
                "        visited.add(u)\n"
                "        for v, w in adj[u]:\n"
                "            nd = d + w\n"
                "            if nd < dist[v]:\n"
                "                dist[v] = nd\n"
                "                heapq.heappush(pq, (nd, v))\n"
                "    return sum(1 for i in range(1, n + 1) if dist[i] <= K)\n"
            ),
        },
    ],
}
