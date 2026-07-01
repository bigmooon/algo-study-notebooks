"""05. 해시테이블(Hash Table)."""

TOPIC = {
    "id": "05_hash_table",
    "title": "05. 해시테이블(Hash Table)",
    "goal_md": (
        "- 해시 함수로 키를 버킷에 매핑해 평균 O(1) 조회를 얻는 원리를 이해한다\n"
        "- 파이썬 `dict`/`set`/`Counter`가 내부적으로 해시테이블임을 안다\n"
        "- 이중 for문(O(n^2))으로 풀던 문제를 해시테이블로 O(n)에 푸는 감각을 익힌다"
    ),
    "recap_qa": [
        ("연결리스트에서 느린 포인터와 빠른 포인터로 사이클을 판별하는 알고리즘을 흔히 '토끼와 거북이'라고 부릅니다. 이 알고리즘의 다른 이름은? (한 단어: OO 알고리즘)",
         "플로이드", "플로이드(Floyd)의 사이클 탐지 알고리즘입니다."),
        ("연결리스트에서 노드를 이미 알고 있을 때 그 다음/이전에 노드를 삽입/삭제하는 시간복잡도는?",
         "O(1)", "포인터만 바꾸면 되므로 O(1)입니다."),
    ],
    "concept_md": (
        "**해시테이블**은 키를 해시 함수로 정수(버킷 인덱스)로 변환해 저장하는 자료구조입니다. "
        "해시 함수가 고르게 분산시키면 평균 O(1)에 삽입/조회/삭제가 가능합니다(충돌이 많으면 최악 O(n)).\n\n"
        "파이썬의 `dict`, `set`, `collections.Counter`가 모두 해시테이블로 구현되어 있습니다.\n\n"
        "- 시간복잡도: 평균 O(1) (조회/삽입/삭제), 최악 O(n) (해시 충돌이 심한 경우)\n"
        "- 언제 쓰나: '본 적 있는지', '몇 번 나왔는지', '짝이 있는지'를 빠르게 확인해야 할 때\n"
        "- 언제 안 쓰나: 순서를 유지해야 하거나(→ 리스트/큐), 범위 질의(구간 최솟값 등)가 필요할 때"
    ),
    "viz_code": (
        "table_size = 7\n"
        "keys = [\"apple\", \"grape\", \"melon\", \"lime\", \"kiwi\"]\n\n"
        "def bucket_of(k):\n"
        "    return sum(ord(c) for c in k) % table_size\n\n"
        "buckets = {i: [] for i in range(table_size)}\n"
        "for k in keys:\n"
        "    buckets[bucket_of(k)].append(k)\n\n"
        "fig, ax = plt.subplots(figsize=(8, 4))\n"
        "for b in range(table_size):\n"
        "    ax.add_patch(plt.Rectangle((b, 0), 1, 1, facecolor=\"#f0f0f0\", edgecolor=\"black\"))\n"
        "    ax.text(b + 0.5, 1.15, f\"bucket {b}\", ha=\"center\", fontsize=9)\n"
        "    for j, k in enumerate(buckets[b]):\n"
        "        ax.text(b + 0.5, -0.4 - 0.4 * j, k, ha=\"center\", fontsize=9,\n"
        "                bbox=dict(boxstyle=\"round\", facecolor=\"#ffe08a\"))\n"
        "ax.set_xlim(0, table_size)\n"
        "ax.set_ylim(-2, 1.6)\n"
        "ax.set_title(\"해시테이블: 키 -> 버킷 배치 (같은 버킷에 모이면 충돌)\")\n"
        "ax.axis(\"off\")\n"
        "plt.show()\n"
    ),
    "core_impl_code": (
        "from collections import Counter\n\n\n"
        "def two_sum_hashmap(arr, target):\n"
        "    \"\"\"정렬 안 된 배열에서도 해시맵으로 O(n)에 두 수의 합을 찾는다.\"\"\"\n"
        "    seen = {}  # 값 -> 인덱스\n"
        "    for i, v in enumerate(arr):\n"
        "        need = target - v\n"
        "        if need in seen:\n"
        "            return (seen[need], i)\n"
        "        seen[v] = i\n"
        "    return None\n\n\n"
        "print(two_sum_hashmap([2, 7, 11, 15], 9))\n"
        "print(Counter([\"a\", \"b\", \"a\", \"c\", \"a\"]))\n"
    ),
    "problems": [
        {
            "title": "두 수의 합 (정렬 안 된 배열)",
            "fn_name": "solution_1",
            "statement_md": (
                "정수 배열 `arr`과 정수 `target`이 주어질 때(정렬되어 있지 않음), 합이 `target`인 두 인덱스 "
                "`(i, j)` (i < j)를 반환하세요. 정답은 항상 존재하고 유일합니다.\n\n"
                "해시맵에 '지금까지 본 값 -> 인덱스'를 저장하며 한 번의 순회로 O(n)에 풀 수 있습니다.\n\n"
                "- 제한사항: 2 <= len(arr) <= 100,000"
            ),
            "stub": (
                "def solution_1(arr, target):\n"
                "    # TODO: 해시맵으로 합이 target인 인덱스 쌍을 O(n)에 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([2, 7, 11, 15], 9), (0, 1)),
                (([3, 2, 4], 6), (1, 2)),
                (([3, 3], 6), (0, 1)),
            ],
            "solution_code": (
                "def solution_1(arr, target):\n"
                "    seen = {}\n"
                "    for i, v in enumerate(arr):\n"
                "        need = target - v\n"
                "        if need in seen:\n"
                "            return (seen[need], i)\n"
                "        seen[v] = i\n"
                "    return None\n"
            ),
        },
        {
            "title": "완주하지 못한 선수",
            "fn_name": "solution_2",
            "statement_md": (
                "마라톤에 참가한 선수 이름 목록 `participant`와 완주한 선수 이름 목록 `completion`이 주어집니다. "
                "동명이인이 있을 수 있습니다. 완주하지 못한 선수 1명의 이름을 반환하세요.\n\n"
                "`Counter`(해시테이블)로 참가자 수에서 완주자 수를 빼면, 남는 이름이 완주하지 못한 선수입니다.\n\n"
                "- 제한사항: 1 <= len(completion) < len(participant) <= 100,000"
            ),
            "stub": (
                "from collections import Counter\n\n\n"
                "def solution_2(participant, completion):\n"
                "    # TODO: Counter로 참가자 - 완주자를 계산해 남는 이름을 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((["leo", "kiku", "eden", "abel"], ["eden", "abel", "kiku"]), "leo"),
                ((["marina", "josipa", "nikola", "vinko", "filipa"], ["josipa", "filipa", "marina", "nikola"]), "vinko"),
                ((["mislav", "stanko", "mislav", "ana"], ["stanko", "ana", "mislav"]), "mislav"),
            ],
            "solution_code": (
                "from collections import Counter\n\n\n"
                "def solution_2(participant, completion):\n"
                "    cnt = Counter(participant)\n"
                "    cnt.subtract(Counter(completion))\n"
                "    for name, c in cnt.items():\n"
                "        if c > 0:\n"
                "            return name\n"
            ),
        },
    ],
}
