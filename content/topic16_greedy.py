"""16. 그리디(Greedy) 알고리즘."""

TOPIC = {
    "id": "16_greedy",
    "title": "16. 그리디(Greedy) 알고리즘",
    "goal_md": (
        "- 매 순간 가장 좋아 보이는 선택을 하는 그리디 전략과, 그것이 통하는 조건을 이해한다\n"
        "- 회의실 배정(활동 선택) 문제를 그림으로 따라가며 왜 '끝나는 시간 순 정렬'이 정답인지 확인한다\n"
        "- 그리디와 DP의 차이(되돌아보지 않음 vs 모든 부분해 비교)를 정리한다"
    ),
    "recap_qa": [
        ("DP가 성립하려면 최적 부분 구조 외에 어떤 조건이 하나 더 필요한가요?",
         "중복 부분 문제", "같은 부분 문제가 반복해서 나와야 캐싱의 이득이 있습니다."),
        ("재귀 호출에 캐시(dict 등)를 더해 필요한 부분만 계산하는 하향식 DP 구현 방식을 뭐라고 부르나요?",
         "메모이제이션", "Memoization이라고 부릅니다."),
    ],
    "concept_md": (
        "**그리디(탐욕법)**는 매 단계에서 지금 당장 가장 좋아 보이는 선택을 하고, 그 선택을 절대 "
        "되돌아보지 않는 전략입니다. DP처럼 모든 경우를 비교하지 않기 때문에 훨씬 빠르지만, "
        "**'지금의 최선 선택이 항상 전체 최적으로 이어진다'는 것이 증명될 때만** 정답을 보장합니다.\n\n"
        "- 시간복잡도: 보통 정렬 비용 O(n log n) + 선형 스캔 O(n)\n"
        "- 대표 예: 회의실 배정(활동 선택 문제) — 끝나는 시간이 빠른 순으로 정렬 후 겹치지 않는 것만 선택\n"
        "- **주의:** 동전 거스름돈 문제는 동전 단위가 1,5,10,50,100처럼 배수 관계일 때만 그리디가 통합니다. "
        "임의의 동전 단위(예: 1,3,4)에서는 그리디가 틀릴 수 있어 DP(15강)가 필요합니다.\n\n"
        "**그리디 vs DP:** 그리디는 한 번 선택하면 끝, DP는 모든 부분 문제의 최적해를 저장해두고 비교합니다."
    ),
    "viz_code": (
        "meetings = [(1, 4), (3, 5), (0, 6), (5, 7), (8, 11), (8, 12), (2, 14), (12, 16)]\n"
        "meetings_sorted = sorted(meetings, key=lambda x: x[1])\n\n"
        "steps = []\n"
        "selected = []\n"
        "last_end = -1\n"
        "for start, end in meetings_sorted:\n"
        "    picked = start >= last_end\n"
        "    snapshot = list(selected)\n\n"
        "    def draw(ax, snapshot=snapshot, start=start, end=end, picked=picked):\n"
        "        for i, (s, e) in enumerate(snapshot):\n"
        "            ax.broken_barh([(s, e - s)], (i, 0.8), facecolors=\"#9ecae1\")\n"
        "        color = \"#2ca02c\" if picked else \"#d62728\"\n"
        "        ax.broken_barh([(start, end - start)], (len(snapshot), 0.8), facecolors=color)\n"
        "        ax.set_xlim(0, 16)\n"
        "        ax.set_ylim(0, len(meetings_sorted) + 1)\n"
        "        ax.set_title(f\"({start},{end}) {'선택' if picked else '건너뜀(겹침)'}\")\n\n"
        "    steps.append(draw)\n"
        "    if picked:\n"
        "        selected.append((start, end))\n"
        "        last_end = end\n\n"
        "play_steps(steps, ncols=3, figsize_per=(3.4, 2.4))\n"
        "print(\"선택된 회의:\", selected)\n"
    ),
    "core_impl_code": (
        "def activity_selection(intervals):\n"
        "    \"\"\"끝나는 시간 순 정렬 후 겹치지 않는 것만 그리디로 선택. O(n log n)\"\"\"\n"
        "    intervals = sorted(intervals, key=lambda x: x[1])\n"
        "    selected = []\n"
        "    last_end = float(\"-inf\")\n"
        "    for s, e in intervals:\n"
        "        if s >= last_end:\n"
        "            selected.append((s, e))\n"
        "            last_end = e\n"
        "    return selected\n\n\n"
        "def greedy_coin_change(coins, amount):\n"
        "    \"\"\"동전 단위가 서로 배수 관계일 때만 정확한 그리디 거스름돈.\"\"\"\n"
        "    coins = sorted(coins, reverse=True)\n"
        "    count = 0\n"
        "    for c in coins:\n"
        "        count += amount // c\n"
        "        amount %= c\n"
        "    return count if amount == 0 else -1\n\n\n"
        "print(activity_selection([(1, 4), (3, 5), (0, 6), (5, 7)]))\n"
        "print(greedy_coin_change([500, 100, 50, 10], 1260))\n"
    ),
    "problems": [
        {
            "title": "회의실 배정",
            "fn_name": "solution_1",
            "statement_md": (
                "회의 시작/끝 시각 쌍의 리스트 `meetings`가 주어질 때, 한 회의실에서 겹치지 않게 진행할 수 "
                "있는 **최대 회의 개수**를 반환하세요.\n\n"
                "끝나는 시각이 빠른 순으로 정렬한 뒤, 이전에 선택한 회의의 끝 시각 이후에 시작하는 회의만 "
                "그리디하게 선택하세요.\n\n"
                "- 제한사항: 0 <= len(meetings) <= 100,000"
            ),
            "stub": (
                "def solution_1(meetings):\n"
                "    # TODO: 끝나는 시각 순으로 정렬 후 그리디하게 겹치지 않는 회의 개수를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (
                    ([(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)],),
                    4,
                ),
                (([(1, 2), (2, 3), (3, 4)],), 3),
                (([],), 0),
            ],
            "solution_code": (
                "def solution_1(meetings):\n"
                "    meetings = sorted(meetings, key=lambda x: x[1])\n"
                "    count = 0\n"
                "    last_end = float(\"-inf\")\n"
                "    for s, e in meetings:\n"
                "        if s >= last_end:\n"
                "            count += 1\n"
                "            last_end = e\n"
                "    return count\n"
            ),
        },
        {
            "title": "체육복",
            "fn_name": "solution_2",
            "statement_md": (
                "학생 수 `n`, 체육복을 도난당한 학생 번호 리스트 `lost`, 여벌 체육복이 있는 학생 번호 리스트 "
                "`reserve`가 주어집니다(도난당했으면서 여벌도 있는 학생은 서로 상쇄). 여벌이 있는 학생은 "
                "바로 옆 번호(±1) 학생에게만 빌려줄 수 있을 때, 체육복을 입을 수 있는 학생 수의 최댓값을 "
                "반환하세요.\n\n"
                "여벌이 있는 학생 번호를 오름차순으로 보며, 바로 앞 번호가 도난당했으면 우선 빌려주는 "
                "그리디로 풀 수 있습니다.\n\n"
                "- 제한사항: 2 <= n <= 100,000"
            ),
            "stub": (
                "def solution_2(n, lost, reserve):\n"
                "    # TODO: 도난/여벌이 겹치는 학생을 상쇄한 뒤, 그리디하게 옆 번호에게 빌려주세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((5, [2, 4], [1, 3, 5]), 5),
                ((5, [2, 4], [3]), 4),
                ((3, [3], [1]), 2),
            ],
            "solution_code": (
                "def solution_2(n, lost, reserve):\n"
                "    lost_set = set(lost) - set(reserve)\n"
                "    reserve_set = set(reserve) - set(lost)\n"
                "    for r in sorted(reserve_set):\n"
                "        if r - 1 in lost_set:\n"
                "            lost_set.remove(r - 1)\n"
                "        elif r + 1 in lost_set:\n"
                "            lost_set.remove(r + 1)\n"
                "    return n - len(lost_set)\n"
            ),
        },
    ],
}
