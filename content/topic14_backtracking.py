"""14. 백트래킹(Backtracking)."""

TOPIC = {
    "id": "14_backtracking",
    "title": "14. 백트래킹(Backtracking)",
    "goal_md": (
        "- 백트래킹이 DFS 기반으로 '선택 -> 재귀 -> 되돌리기'를 반복하는 과정을 그림으로 확인한다\n"
        "- 조건에 안 맞으면 더 깊이 들어가지 않고 가지치기(pruning)하는 이유를 이해한다\n"
        "- 카카오 기출 '타겟 넘버', 'N-Queen' 스타일 문제로 완전탐색+가지치기를 연습한다"
    ),
    "recap_qa": [
        ("가중치 없는 그래프에서 최단 거리를 보장하는 탐색 방법은 BFS와 DFS 중 무엇인가요?",
         "BFS", "큐로 가까운 노드부터 방문하기 때문에 최단 거리가 보장됩니다."),
        ("BFS와 DFS의 시간복잡도는 공통적으로 얼마인가요?", "O(V+E)", "모든 정점과 간선을 한 번씩 살펴보기 때문입니다."),
    ],
    "concept_md": (
        "**백트래킹**은 DFS로 가능한 선택을 하나씩 시도하다가, **더 이상 답이 될 수 없다고 판단되면 즉시 "
        "되돌아가는(backtrack)** 완전탐색 기법입니다. '일단 다 해보되, 가망 없으면 빨리 포기한다'는 것이 "
        "핵심입니다.\n\n"
        "- 패턴: `선택한다 -> 재귀 호출 -> 선택을 취소한다(되돌리기)`\n"
        "- **가지치기(pruning)**: 조건을 어긴 순간 더 깊이 들어가지 않고 바로 포기 — 이게 없으면 완전탐색과 "
        "다를 게 없어 느립니다.\n"
        "- 시간복잡도: 최악의 경우 지수 시간이지만, 가지치기가 잘 되면 실질적으로 훨씬 빠릅니다.\n\n"
        "**언제 쓰나:** 순열/조합/부분집합처럼 '모든 경우의 수'를 만들어야 하거나, N-Queen처럼 조건을 만족하는 "
        "배치를 찾아야 할 때."
    ),
    "viz_code": (
        "arr = [1, 2, 3]\n"
        "n = len(arr)\n"
        "steps = []\n\n"
        "def backtrack(idx, state):\n"
        "    steps.append(lambda ax, state=list(state), idx=idx: draw_array(state, title=f\"idx={idx}, 상태={state}\", ax=ax))\n"
        "    if idx == n:\n"
        "        return\n"
        "    state[idx] = \"IN\"\n"
        "    backtrack(idx + 1, state)\n"
        "    state[idx] = \"OUT\"\n"
        "    backtrack(idx + 1, state)\n"
        "    state[idx] = \"?\"\n\n"
        "backtrack(0, [\"?\"] * n)\n"
        "play_steps(steps, ncols=4, figsize_per=(2.4, 2.2))\n"
    ),
    "core_impl_code": (
        "def subsets(arr):\n"
        "    \"\"\"백트래킹으로 모든 부분집합(공집합 포함)을 생성. O(2^n)\"\"\"\n"
        "    result, path = [], []\n\n"
        "    def backtrack(idx):\n"
        "        if idx == len(arr):\n"
        "            result.append(list(path))\n"
        "            return\n"
        "        path.append(arr[idx])\n"
        "        backtrack(idx + 1)\n"
        "        path.pop()\n"
        "        backtrack(idx + 1)\n\n"
        "    backtrack(0)\n"
        "    return result\n\n\n"
        "def permutations_backtrack(arr):\n"
        "    \"\"\"백트래킹으로 모든 순열을 생성. O(n!)\"\"\"\n"
        "    result, path = [], []\n"
        "    used = [False] * len(arr)\n\n"
        "    def backtrack():\n"
        "        if len(path) == len(arr):\n"
        "            result.append(list(path))\n"
        "            return\n"
        "        for i in range(len(arr)):\n"
        "            if used[i]:\n"
        "                continue\n"
        "            used[i] = True\n"
        "            path.append(arr[i])\n"
        "            backtrack()\n"
        "            path.pop()\n"
        "            used[i] = False\n\n"
        "    backtrack()\n"
        "    return result\n\n\n"
        "print(subsets([1, 2, 3]))\n"
        "print(permutations_backtrack([1, 2, 3]))\n"
    ),
    "problems": [
        {
            "title": "타겟 넘버",
            "fn_name": "solution_1",
            "statement_md": (
                "음이 아닌 정수 배열 `numbers`와 목표값 `target`이 주어집니다. `numbers`의 각 숫자 앞에 "
                "`+` 또는 `-` 부호를 붙여 모두 더했을 때 `target`이 되는 경우의 수를 반환하세요.\n\n"
                "각 인덱스마다 `+`를 선택하는 경우와 `-`를 선택하는 경우 둘 다 재귀로 시도(백트래킹)하세요.\n\n"
                "- 제한사항: 1 <= len(numbers) <= 20"
            ),
            "stub": (
                "def solution_1(numbers, target):\n"
                "    # TODO: 각 숫자에 +/- 를 백트래킹으로 시도해 target이 되는 경우의 수를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([1, 1, 1, 1, 1], 3), 5),
                (([4, 1, 2, 1], 4), 2),
            ],
            "solution_code": (
                "def solution_1(numbers, target):\n"
                "    count = 0\n"
                "    n = len(numbers)\n\n"
                "    def backtrack(idx, total):\n"
                "        nonlocal count\n"
                "        if idx == n:\n"
                "            if total == target:\n"
                "                count += 1\n"
                "            return\n"
                "        backtrack(idx + 1, total + numbers[idx])\n"
                "        backtrack(idx + 1, total - numbers[idx])\n\n"
                "    backtrack(0, 0)\n"
                "    return count\n"
            ),
        },
        {
            "title": "N-Queen",
            "fn_name": "solution_2",
            "statement_md": (
                "`n x n` 체스판에 퀸 `n`개를 서로 공격하지 못하도록(같은 행/열/대각선에 있지 않도록) 놓는 "
                "방법의 수를 반환하세요.\n\n"
                "한 행에 퀸을 하나씩 놓아가며, 현재 열/대각선이 이미 사용 중이면 더 들어가지 않고 즉시 "
                "포기(가지치기)하세요.\n\n"
                "- 제한사항: 1 <= n <= 10"
            ),
            "stub": (
                "def solution_2(n):\n"
                "    # TODO: 행마다 퀸을 놓아가며 열/대각선 충돌을 가지치기로 걸러 경우의 수를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((4,), 2),
                ((1,), 1),
                ((2,), 0),
            ],
            "solution_code": (
                "def solution_2(n):\n"
                "    count = 0\n"
                "    cols = [False] * n\n"
                "    diag1 = [False] * (2 * n)\n"
                "    diag2 = [False] * (2 * n)\n\n"
                "    def backtrack(row):\n"
                "        nonlocal count\n"
                "        if row == n:\n"
                "            count += 1\n"
                "            return\n"
                "        for col in range(n):\n"
                "            d1, d2 = row - col + n, row + col\n"
                "            if cols[col] or diag1[d1] or diag2[d2]:\n"
                "                continue\n"
                "            cols[col] = diag1[d1] = diag2[d2] = True\n"
                "            backtrack(row + 1)\n"
                "            cols[col] = diag1[d1] = diag2[d2] = False\n\n"
                "    backtrack(0)\n"
                "    return count\n"
            ),
        },
    ],
}
