"""15. 다이나믹 프로그래밍(Dynamic Programming)."""

TOPIC = {
    "id": "15_dynamic_programming",
    "title": "15. 다이나믹 프로그래밍(Dynamic Programming, DP)",
    "goal_md": (
        "- 중복되는 부분 문제(overlapping subproblems)를 캐싱해 재계산을 없애는 원리를 이해한다\n"
        "- 메모이제이션(하향식)과 타뷸레이션(상향식) 두 구현 방식을 비교한다\n"
        "- 6강의 O(2^n) 피보나치를 O(n)으로 줄이고, 카카오 기출 '정수 삼각형'을 DP로 풀어본다"
    ),
    "recap_qa": [
        ("백트래킹에서 조건을 어긴 순간 더 깊이 들어가지 않고 즉시 포기하는 것을 뭐라고 부르나요?",
         "가지치기", "pruning이라고도 하며, 불필요한 탐색을 막아줍니다."),
        ("서로 다른 n개의 원소로 만들 수 있는 순열의 개수는? (n을 그대로 사용해 n! 형태로 답하세요)",
         "n!", "첫 자리에 n가지, 다음 자리에 n-1가지... 순서로 곱해지기 때문입니다."),
    ],
    "concept_md": (
        "**다이나믹 프로그래밍(DP)**은 큰 문제를 겹치는 작은 부분 문제로 나눈 뒤, **한 번 계산한 결과를 "
        "저장해두고 재사용**해서 중복 계산을 없애는 기법입니다. 조건 2가지가 필요합니다.\n\n"
        "1. **최적 부분 구조**: 부분 문제의 최적해로 전체 문제의 최적해를 만들 수 있음\n"
        "2. **중복 부분 문제**: 같은 부분 문제가 여러 번 반복해서 등장함 (6강 피보나치의 fib(2) 중복 계산을 "
        "떠올려보세요)\n\n"
        "**두 가지 구현 방식:**\n"
        "- **메모이제이션(하향식)**: 재귀 + 캐시(dict). 필요한 것만 계산.\n"
        "- **타뷸레이션(상향식)**: 반복문 + 배열(dp 테이블). 작은 문제부터 차례로 채움. 재귀 깊이 제한이 없어 "
        "더 안전할 때가 많습니다.\n\n"
        "메모이제이션을 적용하면 피보나치는 O(2^n) -> **O(n)**으로 줄어듭니다."
    ),
    "viz_code": (
        "n = 10\n"
        "dp = [0] * (n + 1)\n"
        "dp[1] = 1\n"
        "steps = [lambda ax, state=list(dp): draw_array(state, pointers={\"i\": 1}, title=\"dp[1]=1 (base case)\", ax=ax)]\n"
        "for i in range(2, n + 1):\n"
        "    dp[i] = dp[i - 1] + dp[i - 2]\n"
        "    steps.append(lambda ax, state=list(dp), i=i: draw_array(state, pointers={\"i\": i}, title=f\"dp[{i}] = dp[{i-1}]+dp[{i-2}] = {dp[i]}\", ax=ax))\n\n"
        "play_steps(steps, ncols=3, figsize_per=(3, 2.2))\n"
    ),
    "core_impl_code": (
        "def fib_memo(n, cache=None):\n"
        "    \"\"\"하향식(메모이제이션): O(n)\"\"\"\n"
        "    if cache is None:\n"
        "        cache = {}\n"
        "    if n < 2:\n"
        "        return n\n"
        "    if n in cache:\n"
        "        return cache[n]\n"
        "    cache[n] = fib_memo(n - 1, cache) + fib_memo(n - 2, cache)\n"
        "    return cache[n]\n\n\n"
        "def fib_tabulation(n):\n"
        "    \"\"\"상향식(타뷸레이션): O(n)\"\"\"\n"
        "    if n < 2:\n"
        "        return n\n"
        "    dp = [0] * (n + 1)\n"
        "    dp[1] = 1\n"
        "    for i in range(2, n + 1):\n"
        "        dp[i] = dp[i - 1] + dp[i - 2]\n"
        "    return dp[n]\n\n\n"
        "def knapsack_01(weights, values, capacity):\n"
        "    \"\"\"0/1 배낭 문제: dp[i][w] = i번째까지 물건으로 무게 w를 넘지 않는 최대 가치.\"\"\"\n"
        "    n = len(weights)\n"
        "    dp = [[0] * (capacity + 1) for _ in range(n + 1)]\n"
        "    for i in range(1, n + 1):\n"
        "        for w in range(capacity + 1):\n"
        "            dp[i][w] = dp[i - 1][w]\n"
        "            if weights[i - 1] <= w:\n"
        "                dp[i][w] = max(dp[i][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])\n"
        "    return dp[n][capacity]\n\n\n"
        "print(fib_memo(50), fib_tabulation(50))\n"
        "print(knapsack_01([2, 3, 4, 5], [3, 4, 5, 6], 5))\n"
    ),
    "problems": [
        {
            "title": "피보나치 빠르게 계산하기",
            "fn_name": "solution_1",
            "statement_md": (
                "정수 `n`이 주어질 때 `n`번째 피보나치 수를 반환하세요. (fib(0)=0, fib(1)=1)\n\n"
                "6강에서 본 순수 재귀는 O(2^n)이라 `n`이 조금만 커져도 매우 느려집니다. 메모이제이션이나 "
                "타뷸레이션으로 O(n)에 계산하세요.\n\n"
                "- 제한사항: 0 <= n <= 50"
            ),
            "stub": (
                "def solution_1(n):\n"
                "    # TODO: 메모이제이션 또는 타뷸레이션으로 O(n)에 n번째 피보나치 수를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((10,), 55),
                ((0,), 0),
                ((1,), 1),
                ((50,), 12586269025),
            ],
            "solution_code": (
                "def solution_1(n):\n"
                "    if n < 2:\n"
                "        return n\n"
                "    dp = [0] * (n + 1)\n"
                "    dp[1] = 1\n"
                "    for i in range(2, n + 1):\n"
                "        dp[i] = dp[i - 1] + dp[i - 2]\n"
                "    return dp[n]\n"
            ),
        },
        {
            "title": "정수 삼각형",
            "fn_name": "solution_2",
            "statement_md": (
                "삼각형 모양의 숫자 배열 `triangle`(리스트의 리스트)이 주어집니다. 맨 위에서 시작해 "
                "각 층에서 바로 아래 칸 또는 오른쪽 아래 칸으로만 이동해 맨 아래층까지 내려갈 때, 지나간 "
                "숫자의 합의 최댓값을 반환하세요.\n\n"
                "맨 아래층부터 위로 올라가며(상향식 DP), `dp[j] = triangle[i][j] + max(dp[j], dp[j+1])`로 "
                "누적하면 O(n^2)에 풀 수 있습니다.\n\n"
                "- 제한사항: 1 <= len(triangle) <= 500"
            ),
            "stub": (
                "def solution_2(triangle):\n"
                "    # TODO: 아래층부터 위로 올라가며 최대 경로 합을 DP로 구하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([[7], [3, 8], [8, 1, 0], [2, 7, 4, 4], [4, 5, 2, 6, 5]],), 30),
                (([[1], [2, 3]],), 4),
                (([[5]],), 5),
            ],
            "solution_code": (
                "def solution_2(triangle):\n"
                "    n = len(triangle)\n"
                "    dp = list(triangle[-1])\n"
                "    for i in range(n - 2, -1, -1):\n"
                "        for j in range(len(triangle[i])):\n"
                "            dp[j] = triangle[i][j] + max(dp[j], dp[j + 1])\n"
                "    return dp[0]\n"
            ),
        },
    ],
}
