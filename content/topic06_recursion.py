"""06. 재귀(Recursion)."""

TOPIC = {
    "id": "06_recursion",
    "title": "06. 재귀(Recursion)",
    "goal_md": (
        "- 재귀 함수의 기본 형태(base case + recursive case)를 이해한다\n"
        "- 재귀 호출이 만드는 호출 트리를 그림으로 확인하고, 중복 계산 문제를 체감한다\n"
        "- 팩토리얼, 하노이의 탑처럼 재귀로 자연스럽게 풀리는 문제를 연습한다"
    ),
    "recap_qa": [
        ("해시테이블에서 조회/삽입/삭제의 평균 시간복잡도는?", "O(1)", "해시 충돌이 적으면 평균 O(1)입니다."),
        ("파이썬에서 등장 횟수를 셀 때 자주 쓰는 해시테이블 기반 클래스는? (collections.OO 형태로 답하세요)",
         "Counter", "collections.Counter는 해시테이블 기반으로 개수를 셉니다."),
    ],
    "concept_md": (
        "**재귀**는 함수가 자기 자신을 더 작은 입력으로 호출하는 방식입니다. 반드시 다음 두 가지가 필요합니다.\n\n"
        "1. **base case(종료 조건)**: 더 이상 쪼갤 수 없을 때 바로 답을 반환\n"
        "2. **recursive case**: 더 작은 문제로 쪼개서 자기 자신을 호출\n\n"
        "재귀 호출은 내부적으로 **콜스택**에 쌓이므로, 너무 깊으면 `RecursionError`가 날 수 있습니다(파이썬 기본 한도 1000).\n\n"
        "**주의:** 피보나치처럼 단순 재귀는 같은 부분 문제를 여러 번 계산해 O(2^n)까지 느려질 수 있습니다. "
        "이 중복 계산 문제는 15강(다이나믹 프로그래밍)에서 메모이제이션으로 해결합니다."
    ),
    "viz_code": (
        "def build_call_tree(n):\n"
        "    node = TreeNode(f\"fib({n})\")\n"
        "    if n >= 2:\n"
        "        node.left = build_call_tree(n - 1)\n"
        "        node.right = build_call_tree(n - 2)\n"
        "    return node\n\n"
        "call_tree = build_call_tree(4)\n"
        "draw_tree(call_tree, title=\"fib(4) 재귀 호출 트리 (fib(2)가 두 번 계산됨에 주목)\")\n"
    ),
    "core_impl_code": (
        "def factorial(n):\n"
        "    \"\"\"n! = n * (n-1)!, base case: 0! = 1\"\"\"\n"
        "    if n == 0:\n"
        "        return 1\n"
        "    return n * factorial(n - 1)\n\n\n"
        "def fib_naive(n):\n"
        "    \"\"\"O(2^n): 메모이제이션 없이 순수 재귀 (일부러 비효율적인 버전).\"\"\"\n"
        "    if n < 2:\n"
        "        return n\n"
        "    return fib_naive(n - 1) + fib_naive(n - 2)\n\n\n"
        "print(factorial(5))\n"
        "print(fib_naive(10))\n"
    ),
    "problems": [
        {
            "title": "팩토리얼 계산",
            "fn_name": "solution_1",
            "statement_md": (
                "음이 아닌 정수 `n`이 주어질 때 `n!`(팩토리얼)을 재귀로 계산해 반환하세요.\n\n"
                "- 제한사항: 0 <= n <= 20"
            ),
            "stub": (
                "def solution_1(n):\n"
                "    # TODO: 재귀로 n!을 계산하세요. base case: n == 0 -> 1\n"
                "    pass\n"
            ),
            "cases": [
                ((0,), 1),
                ((5,), 120),
                ((10,), 3628800),
            ],
            "solution_code": (
                "def solution_1(n):\n"
                "    if n == 0:\n"
                "        return 1\n"
                "    return n * solution_1(n - 1)\n"
            ),
        },
        {
            "title": "하노이의 탑 이동 순서",
            "fn_name": "solution_2",
            "statement_md": (
                "원판 `n`개를 기둥 `'A'`에서 `'C'`로(보조 기둥 `'B'` 사용) 옮기는 규칙(한 번에 한 개, 큰 원판이 "
                "작은 원판 위에 올 수 없음)에 따라 이동 순서를 `[(출발기둥, 도착기둥), ...]` 리스트로 반환하세요.\n\n"
                "재귀 아이디어: n개를 옮기려면 `(1) 위 n-1개를 보조 기둥으로 옮기고 (2) 가장 큰 원판을 목표 기둥으로 "
                "옮긴 뒤 (3) n-1개를 보조 기둥에서 목표 기둥으로 옮긴다.`\n\n"
                "- 제한사항: 1 <= n <= 10"
            ),
            "stub": (
                "def solution_2(n):\n"
                "    # TODO: 재귀로 하노이의 탑 이동 순서를 [(출발기둥, 도착기둥), ...] 리스트로 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((1,), [("A", "C")]),
                ((2,), [("A", "B"), ("A", "C"), ("B", "C")]),
                ((3,), [("A", "C"), ("A", "B"), ("C", "B"), ("A", "C"), ("B", "A"), ("B", "C"), ("A", "C")]),
            ],
            "solution_code": (
                "def solution_2(n):\n"
                "    moves = []\n\n"
                "    def solve(k, source, target, aux):\n"
                "        if k == 0:\n"
                "            return\n"
                "        solve(k - 1, source, aux, target)\n"
                "        moves.append((source, target))\n"
                "        solve(k - 1, aux, target, source)\n\n"
                "    solve(n, 'A', 'C', 'B')\n"
                "    return moves\n"
            ),
        },
    ],
}
