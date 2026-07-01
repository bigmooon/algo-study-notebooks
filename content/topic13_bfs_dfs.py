"""13. BFS(너비 우선 탐색)와 DFS(깊이 우선 탐색)."""

TOPIC = {
    "id": "13_bfs_dfs",
    "title": "13. BFS(너비 우선 탐색)와 DFS(깊이 우선 탐색)",
    "goal_md": (
        "- BFS(큐)와 DFS(스택/재귀)가 그래프를 탐색하는 방식의 차이를 그림으로 확인한다\n"
        "- 두 알고리즘 모두 O(V+E)임을 이해하고, 언제 무엇을 쓰는지 감을 잡는다\n"
        "- 방문 순서를 직접 구현하는 문제로 두 탐색을 비교 연습한다"
    ),
    "recap_qa": [
        ("정점 수가 많고 간선이 적은 그래프에서 주로 쓰는 표현 방식은 무엇인가요? (인접행렬/인접리스트)",
         "인접리스트", "메모리를 O(V+E)만 쓰기 때문에 정점이 많을 때 유리합니다."),
        ("인접행렬의 공간복잡도는?", "O(V^2)", "정점 개수의 제곱만큼 칸이 필요합니다."),
    ],
    "concept_md": (
        "**BFS(너비 우선 탐색)**는 **큐**를 사용해 시작점에서 가까운 노드부터 한 단계씩 넓게 방문합니다. "
        "가중치 없는 그래프에서 BFS로 방문하면 **최단 거리**가 보장됩니다.\n\n"
        "**DFS(깊이 우선 탐색)**는 **스택(또는 재귀)**을 사용해 한 방향으로 끝까지 파고들었다가 막히면 "
        "되돌아옵니다. 경로 자체를 탐색하거나(백트래킹 14강과 연결), 연결 요소를 찾을 때 자주 쓰입니다.\n\n"
        "| | 자료구조 | 방문 순서 | 시간복잡도 |\n"
        "|---|---|---|---|\n"
        "| BFS | 큐 | 가까운 노드부터(레벨 순) | O(V+E) |\n"
        "| DFS | 스택/재귀 | 한 방향으로 끝까지 | O(V+E) |\n\n"
        "**언제 쓰나:** 최단 거리/레벨이 중요하면 BFS, 모든 경로를 다 뒤져야 하거나 연결 여부만 확인하면 DFS."
    ),
    "viz_code": (
        "import networkx as nx\n"
        "from collections import deque\n\n"
        "edges = [(\"A\", \"B\"), (\"A\", \"C\"), (\"B\", \"D\"), (\"C\", \"D\"), (\"D\", \"E\"), (\"C\", \"F\")]\n"
        "g = Graph(edges, directed=False)\n"
        "G = g.to_networkx()\n"
        "pos = nx.spring_layout(G, seed=42)\n\n"
        "visited = {\"A\"}\n"
        "queue = deque([\"A\"])\n"
        "order = [\"A\"]\n"
        "steps = [lambda ax: draw_graph(G, visited=set(visited), current=\"A\", pos=pos, title=\"BFS 시작: A\", ax=ax)]\n"
        "while queue:\n"
        "    cur = queue.popleft()\n"
        "    for nxt, _ in sorted(g.neighbors(cur)):\n"
        "        if nxt not in visited:\n"
        "            visited.add(nxt)\n"
        "            queue.append(nxt)\n"
        "            order.append(nxt)\n"
        "            steps.append(lambda ax, v=set(visited), c=nxt: draw_graph(G, visited=v, current=c, pos=pos, title=f\"BFS 방문: {c}\", ax=ax))\n\n"
        "print(\"BFS 방문 순서:\", order)\n"
        "play_steps(steps, ncols=3, figsize_per=(3, 2.6))\n"
    ),
    "core_impl_code": (
        "from collections import deque\n\n\n"
        "def bfs(g, start):\n"
        "    \"\"\"큐로 가까운 노드부터 방문. O(V+E)\"\"\"\n"
        "    visited = {start}\n"
        "    order = []\n"
        "    queue = deque([start])\n"
        "    while queue:\n"
        "        cur = queue.popleft()\n"
        "        order.append(cur)\n"
        "        for nxt, _ in sorted(g.neighbors(cur)):\n"
        "            if nxt not in visited:\n"
        "                visited.add(nxt)\n"
        "                queue.append(nxt)\n"
        "    return order\n\n\n"
        "def dfs(g, start):\n"
        "    \"\"\"재귀(콜스택)로 한 방향으로 끝까지 파고든다. O(V+E)\"\"\"\n"
        "    visited = {start}\n"
        "    order = []\n\n"
        "    def visit(node):\n"
        "        order.append(node)\n"
        "        for nxt, _ in sorted(g.neighbors(node)):\n"
        "            if nxt not in visited:\n"
        "                visited.add(nxt)\n"
        "                visit(nxt)\n\n"
        "    visit(start)\n"
        "    return order\n\n\n"
        "g = Graph([(\"A\", \"B\"), (\"A\", \"C\"), (\"B\", \"D\"), (\"C\", \"D\")], directed=False)\n"
        "print(\"BFS:\", bfs(g, \"A\"))\n"
        "print(\"DFS:\", dfs(g, \"A\"))\n"
    ),
    "problems": [
        {
            "title": "그래프 탐색 순서 (BFS)",
            "fn_name": "solution_1",
            "statement_md": (
                "정점 개수 `n`(1번부터 n번까지), 무방향 간선 리스트 `edges`, 시작 정점 `start`가 주어질 때 "
                "BFS 방문 순서를 리스트로 반환하세요. 여러 이웃 중에서는 **번호가 작은 정점을 먼저** 방문합니다.\n\n"
                "- 제한사항: 1 <= n <= 1,000"
            ),
            "stub": (
                "from collections import deque\n\n\n"
                "def solution_1(n, edges, start):\n"
                "    # TODO: 큐를 이용해 작은 번호 우선으로 BFS 방문 순서를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (
                    (4, [(1, 2), (1, 3), (1, 4), (2, 4), (3, 4)], 1),
                    [1, 2, 3, 4],
                ),
                ((3, [(1, 2), (2, 3)], 1), [1, 2, 3]),
            ],
            "solution_code": (
                "from collections import deque\n\n\n"
                "def solution_1(n, edges, start):\n"
                "    adj = {i: [] for i in range(1, n + 1)}\n"
                "    for u, v in edges:\n"
                "        adj[u].append(v)\n"
                "        adj[v].append(u)\n"
                "    for k in adj:\n"
                "        adj[k].sort()\n"
                "    visited = {start}\n"
                "    order = [start]\n"
                "    queue = deque([start])\n"
                "    while queue:\n"
                "        cur = queue.popleft()\n"
                "        for nxt in adj[cur]:\n"
                "            if nxt not in visited:\n"
                "                visited.add(nxt)\n"
                "                order.append(nxt)\n"
                "                queue.append(nxt)\n"
                "    return order\n"
            ),
        },
        {
            "title": "그래프 탐색 순서 (DFS)",
            "fn_name": "solution_2",
            "statement_md": (
                "위와 같은 입력(`n`, `edges`, `start`)에 대해 이번엔 **DFS** 방문 순서를 반환하세요. "
                "여러 이웃 중에서는 **번호가 작은 정점을 먼저** 방문합니다.\n\n"
                "- 제한사항: 1 <= n <= 1,000"
            ),
            "stub": (
                "def solution_2(n, edges, start):\n"
                "    # TODO: 재귀(또는 스택)로 작은 번호 우선 DFS 방문 순서를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (
                    (4, [(1, 2), (1, 3), (1, 4), (2, 4), (3, 4)], 1),
                    [1, 2, 4, 3],
                ),
                ((3, [(1, 2), (2, 3)], 1), [1, 2, 3]),
            ],
            "solution_code": (
                "def solution_2(n, edges, start):\n"
                "    adj = {i: [] for i in range(1, n + 1)}\n"
                "    for u, v in edges:\n"
                "        adj[u].append(v)\n"
                "        adj[v].append(u)\n"
                "    for k in adj:\n"
                "        adj[k].sort()\n"
                "    visited = {start}\n"
                "    order = []\n\n"
                "    def visit(node):\n"
                "        order.append(node)\n"
                "        for nxt in adj[node]:\n"
                "            if nxt not in visited:\n"
                "                visited.add(nxt)\n"
                "                visit(nxt)\n\n"
                "    visit(start)\n"
                "    return order\n"
            ),
        },
    ],
}
