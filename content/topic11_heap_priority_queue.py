"""11. 힙(Heap)과 우선순위 큐(Priority Queue)."""

TOPIC = {
    "id": "11_heap_priority_queue",
    "title": "11. 힙(Heap)과 우선순위 큐(Priority Queue)",
    "goal_md": (
        "- 힙이 배열로 표현되는 완전 이진트리임을 이해한다 (부모 i -> 자식 2i+1, 2i+2)\n"
        "- 파이썬 `heapq`(최소 힙)로 삽입/최솟값 추출을 O(log n)에 하는 법을 익힌다\n"
        "- 카카오 기출 '디스크 컨트롤러' 스타일 우선순위 큐 시뮬레이션을 풀어본다"
    ),
    "recap_qa": [
        ("BST에서 중위 순회(inorder)를 하면 값들이 항상 어떤 순서로 나오나요?",
         "오름차순", "왼쪽 -> 노드 -> 오른쪽 순서로 방문하면 항상 정렬된 순서가 됩니다."),
        ("BST에서 값 삽입/탐색의 평균 시간복잡도는?", "O(log n)", "트리 높이만큼만 내려가면 되기 때문입니다."),
    ],
    "concept_md": (
        "**힙**은 '부모가 항상 자식보다 작다(최소 힙)' 또는 '항상 크다(최대 힙)'는 규칙을 만족하는 완전 "
        "이진트리입니다. 배열 하나로 표현할 수 있어서(인덱스 i의 자식은 2i+1, 2i+2) 트리 포인터 없이도 "
        "구현이 간단합니다.\n\n"
        "- 삽입(`heappush`): 맨 끝에 넣고 부모와 비교하며 위로 올림(sift-up) — O(log n)\n"
        "- 최솟값 추출(`heappop`): 루트를 꺼내고 맨 끝 원소를 루트로 옮긴 뒤 자식과 비교하며 내림(sift-down) — O(log n)\n\n"
        "파이썬 `heapq`는 **최소 힙만** 지원합니다. 최대 힙이 필요하면 값을 음수로 뒤집어 넣으세요.\n\n"
        "**언제 쓰나:** '항상 가장 작은(혹은 큰) 것부터 처리'해야 하는 문제 — K번째 값, 작업 스케줄링, "
        "다익스트라 최단 경로(17강)의 우선순위 큐 등."
    ),
    "viz_code": (
        "import heapq\n\n"
        "def heap_array_to_tree(heap):\n"
        "    if not heap:\n"
        "        return None\n"
        "    nodes = [TreeNode(v) for v in heap]\n"
        "    for i in range(len(nodes)):\n"
        "        li, ri = 2 * i + 1, 2 * i + 2\n"
        "        if li < len(nodes):\n"
        "            nodes[i].left = nodes[li]\n"
        "        if ri < len(nodes):\n"
        "            nodes[i].right = nodes[ri]\n"
        "    return nodes[0]\n\n"
        "values = [5, 3, 8, 1, 9, 2]\n"
        "heap = []\n"
        "steps = []\n"
        "for v in values:\n"
        "    heapq.heappush(heap, v)\n"
        "    tree = heap_array_to_tree(heap)\n"
        "    steps.append(lambda ax, tree=tree, v=v, snap=list(heap): draw_tree(tree, highlight={v}, title=f\"{v} 삽입 후 heap={snap}\", ax=ax))\n\n"
        "play_steps(steps, ncols=3, figsize_per=(3, 2.6))\n"
    ),
    "core_impl_code": (
        "import heapq\n\n\n"
        "def kth_smallest(arr, k):\n"
        "    \"\"\"힙으로 k번째 작은 값을 O(n + k log n)에 구한다.\"\"\"\n"
        "    heap = list(arr)\n"
        "    heapq.heapify(heap)\n"
        "    val = None\n"
        "    for _ in range(k):\n"
        "        val = heapq.heappop(heap)\n"
        "    return val\n\n\n"
        "max_heap = []\n"
        "for v in [3, 1, 4, 1, 5]:\n"
        "    heapq.heappush(max_heap, -v)  # 최대 힙 흉내: 부호 반전\n"
        "print(-heapq.heappop(max_heap))  # 가장 큰 값\n"
        "print(kth_smallest([5, 3, 8, 1, 9, 2], 3))\n"
    ),
    "problems": [
        {
            "title": "K번째 최솟값 구하기",
            "fn_name": "solution_1",
            "statement_md": (
                "정수 배열 `arr`과 정수 `k`가 주어질 때, `k`번째로 작은 값(1-indexed, 중복 포함)을 반환하세요.\n\n"
                "힙에 전체를 넣고 `k`번 꺼내면 O(n + k log n)에 풀 수 있습니다.\n\n"
                "- 제한사항: 1 <= k <= len(arr) <= 100,000"
            ),
            "stub": (
                "import heapq\n\n\n"
                "def solution_1(arr, k):\n"
                "    # TODO: 힙을 이용해 k번째로 작은 값을 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([5, 3, 8, 1, 9, 2], 3), 3),
                (([7], 1), 7),
                (([4, 4, 4], 2), 4),
            ],
            "solution_code": (
                "import heapq\n\n\n"
                "def solution_1(arr, k):\n"
                "    heap = list(arr)\n"
                "    heapq.heapify(heap)\n"
                "    val = None\n"
                "    for _ in range(k):\n"
                "        val = heapq.heappop(heap)\n"
                "    return val\n"
            ),
        },
        {
            "title": "디스크 컨트롤러",
            "fn_name": "solution_2",
            "statement_md": (
                "각 작업이 `[요청시각, 소요시간]`으로 주어지는 리스트 `jobs`가 있습니다. 디스크 컨트롤러는 "
                "한 번에 한 작업만 처리할 수 있고, 처리 중이 아닐 때는 **대기 중인 작업 중 소요시간이 가장 "
                "짧은 것부터** 처리합니다(요청이 안 왔다면 기다립니다). 모든 작업의 "
                "'대기시간+소요시간'(응답시간) 평균을 정수로 내림하여 반환하세요.\n\n"
                "현재 시각에 요청이 들어온 작업들을 최소 힙(소요시간 기준)에 넣고, 힙이 비어있으면 다음 "
                "요청 시각으로 점프하세요.\n\n"
                "- 제한사항: 1 <= len(jobs) <= 500"
            ),
            "stub": (
                "import heapq\n\n\n"
                "def solution_2(jobs):\n"
                "    # TODO: 최소 힙(소요시간 기준)으로 시뮬레이션해 평균 응답시간을 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([[0, 3], [1, 9], [2, 6]],), 9),
                (([[0, 5]],), 5),
            ],
            "solution_code": (
                "import heapq\n\n\n"
                "def solution_2(jobs):\n"
                "    jobs = sorted(jobs)\n"
                "    n = len(jobs)\n"
                "    current_time = 0\n"
                "    finished = 0\n"
                "    total_wait = 0\n"
                "    i = 0\n"
                "    heap = []\n"
                "    while finished < n:\n"
                "        while i < n and jobs[i][0] <= current_time:\n"
                "            heapq.heappush(heap, (jobs[i][1], jobs[i][0]))\n"
                "            i += 1\n"
                "        if heap:\n"
                "            duration, start = heapq.heappop(heap)\n"
                "            current_time += duration\n"
                "            total_wait += current_time - start\n"
                "            finished += 1\n"
                "        else:\n"
                "            current_time = jobs[i][0]\n"
                "    return total_wait // n\n"
            ),
        },
    ],
}
