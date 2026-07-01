"""12. 그래프(Graph) 표현 방법."""

TOPIC = {
    "id": "12_graph_representation",
    "title": "12. 그래프(Graph) 표현 방법",
    "goal_md": (
        "- 그래프의 기본 용어(정점/간선/방향/가중치)를 이해한다\n"
        "- 인접행렬과 인접리스트, 두 표현 방식의 메모리/속도 차이를 비교한다\n"
        "- 다음 강의(BFS/DFS)의 준비 단계로 그래프를 코드로 표현하는 연습을 한다"
    ),
    "recap_qa": [
        ("힙에서 삽입과 최솟값 추출의 시간복잡도는?", "O(log n)", "완전 이진트리 높이만큼만 이동하면 되기 때문입니다."),
        ("파이썬 heapq는 기본적으로 최소 힙과 최대 힙 중 어느 것을 지원하나요?", "최소 힙", "최대 힙이 필요하면 부호를 반전해서 넣습니다."),
    ],
    "concept_md": (
        "**그래프**는 정점(vertex/node)과 그 사이를 잇는 간선(edge)의 집합입니다. 간선에 방향이 있으면 "
        "**방향 그래프**, 없으면 **무방향 그래프**, 간선에 비용이 있으면 **가중치 그래프**라고 부릅니다.\n\n"
        "**표현 방법 2가지:**\n\n"
        "| 방식 | 공간복잡도 | 간선 존재 확인 | 언제 쓰나 |\n"
        "|---|---|---|---|\n"
        "| 인접행렬 (2차원 배열) | O(V^2) | O(1) | 정점 수가 적고 간선이 많은(밀집) 그래프 |\n"
        "| 인접리스트 (dict/list of list) | O(V+E) | O(degree) | 정점 수가 많고 간선이 적은(희소) 그래프 — 코딩테스트 대부분 |\n\n"
        "코딩테스트에서는 정점 수가 커질 수 있어 대부분 **인접리스트**를 씁니다. `utils.structures.Graph`가 "
        "인접리스트를 감싼 얇은 래퍼입니다."
    ),
    "viz_code": (
        "edges = [(\"A\", \"B\", 4), (\"A\", \"C\", 1), (\"C\", \"B\", 2), (\"B\", \"D\", 5), (\"C\", \"D\", 8), (\"D\", \"E\", 3)]\n"
        "g = Graph(edges, directed=False)\n"
        "G = g.to_networkx()\n"
        "draw_graph(G, title=\"예제 그래프 (인접리스트로 표현)\")\n\n"
        "print(\"인접리스트:\")\n"
        "for node in g.nodes():\n"
        "    print(node, \"->\", g.neighbors(node))\n"
    ),
    "core_impl_code": (
        "def edges_to_adj_matrix(n, edges):\n"
        "    \"\"\"무방향 그래프: 인접행렬로 표현 (O(V^2) 공간).\"\"\"\n"
        "    matrix = [[0] * n for _ in range(n)]\n"
        "    for u, v, w in edges:\n"
        "        matrix[u][v] = w\n"
        "        matrix[v][u] = w\n"
        "    return matrix\n\n\n"
        "def edges_to_adj_list(n, edges):\n"
        "    \"\"\"무방향 그래프: 인접리스트로 표현 (O(V+E) 공간).\"\"\"\n"
        "    adj = {i: [] for i in range(n)}\n"
        "    for u, v, w in edges:\n"
        "        adj[u].append((v, w))\n"
        "        adj[v].append((u, w))\n"
        "    return adj\n\n\n"
        "edges = [(0, 1, 1), (1, 2, 1), (0, 2, 1)]\n"
        "print(edges_to_adj_matrix(3, edges))\n"
        "print(edges_to_adj_list(3, edges))\n"
    ),
    "problems": [
        {
            "title": "인접리스트 만들기",
            "fn_name": "solution_1",
            "statement_md": (
                "정점 개수 `n`과 무방향 간선 리스트 `edges`(각 원소는 `(u, v)`)가 주어질 때, 각 정점의 "
                "이웃 목록을 오름차순으로 정렬한 인접리스트(리스트의 리스트, 인덱스 = 정점 번호)를 "
                "반환하세요.\n\n"
                "- 제한사항: 1 <= n <= 100,000, 0 <= u, v < n"
            ),
            "stub": (
                "def solution_1(n, edges):\n"
                "    # TODO: 인접리스트를 만들고 각 정점의 이웃을 오름차순 정렬해서 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (
                    (4, [(0, 1), (1, 2), (2, 3), (0, 3)]),
                    [[1, 3], [0, 2], [1, 3], [0, 2]],
                ),
                ((3, [(0, 1)]), [[1], [0], []]),
                ((1, []), [[]]),
            ],
            "solution_code": (
                "def solution_1(n, edges):\n"
                "    adj = [[] for _ in range(n)]\n"
                "    for u, v in edges:\n"
                "        adj[u].append(v)\n"
                "        adj[v].append(u)\n"
                "    return [sorted(neigh) for neigh in adj]\n"
            ),
        },
        {
            "title": "각 정점의 차수 구하기",
            "fn_name": "solution_2",
            "statement_md": (
                "정점 개수 `n`과 무방향 간선 리스트 `edges`(각 원소는 `(u, v)`)가 주어질 때, 각 정점의 "
                "차수(degree, 연결된 간선 수)를 인덱스 = 정점 번호인 리스트로 반환하세요.\n\n"
                "- 제한사항: 1 <= n <= 100,000, 0 <= u, v < n"
            ),
            "stub": (
                "def solution_2(n, edges):\n"
                "    # TODO: 각 정점의 차수를 담은 리스트를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((4, [(0, 1), (1, 2), (2, 3), (0, 3)]), [2, 2, 2, 2]),
                ((3, [(0, 1), (0, 2)]), [2, 1, 1]),
                ((1, []), [0]),
            ],
            "solution_code": (
                "def solution_2(n, edges):\n"
                "    degree = [0] * n\n"
                "    for u, v in edges:\n"
                "        degree[u] += 1\n"
                "        degree[v] += 1\n"
                "    return degree\n"
            ),
        },
    ],
}
