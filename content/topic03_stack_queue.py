"""03. 스택(Stack)과 큐(Queue)."""

TOPIC = {
    "id": "03_stack_queue",
    "title": "03. 스택(Stack)과 큐(Queue)",
    "goal_md": (
        "- 스택(LIFO)과 큐(FIFO)의 동작 방식을 이해한다\n"
        "- 괄호 검사, 되돌리기(undo) 등 스택의 대표 활용을 익힌다\n"
        "- 큐를 이용한 대기열 시뮬레이션(카카오 '프린터' 스타일 문제)을 풀어본다"
    ),
    "recap_qa": [
        ("정렬된 배열에서 두 지점을 안쪽으로 좁혀가며 답을 찾는 기법의 이름은?",
         "투 포인터", "Two Pointer 기법입니다."),
        ("투 포인터로 두 수의 합을 찾을 때 시간복잡도는 보통 얼마인가요?",
         "O(n)", "각 포인터가 최대 n번만 움직이므로 O(n)입니다."),
    ],
    "concept_md": (
        "**스택(Stack)**은 나중에 넣은 것이 먼저 나오는 LIFO(Last In First Out) 구조입니다. "
        "`push`/`pop` 모두 O(1)이며, 괄호 짝 검사, 실행 취소(undo), 함수 호출 스택, DFS 등에 쓰입니다.\n\n"
        "**큐(Queue)**는 먼저 넣은 것이 먼저 나오는 FIFO(First In First Out) 구조입니다. "
        "파이썬 리스트의 `pop(0)`은 O(n)이므로, 큐는 반드시 `collections.deque`로 구현해 "
        "`append`/`popleft` 모두 O(1)이 되게 합니다. 프린터 대기열, BFS 등에 쓰입니다.\n\n"
        "- 시간복잡도: 스택/큐 모두 삽입/삭제 O(1) (deque 기준)\n"
        "- 언제 쓰나: 순서를 되돌려야 하면 스택, 순서를 유지해야 하면 큐"
    ),
    "viz_code": (
        "ops = [(\"push\", 1), (\"push\", 2), (\"push\", 3), (\"pop\", None), (\"push\", 4)]\n"
        "stack = []\n"
        "steps = []\n\n"
        "def make_step(state, title):\n"
        "    state = list(state) if state else [0]\n"
        "    pointers = {\"top\": len(state) - 1} if state else {}\n"
        "    return lambda ax, state=state, pointers=pointers, title=title: draw_array(state, pointers=pointers, title=title, ax=ax)\n\n"
        "for op, val in ops:\n"
        "    if op == \"push\":\n"
        "        stack.append(val)\n"
        "        steps.append(make_step(stack, f\"push({val}) -> {stack}\"))\n"
        "    else:\n"
        "        popped = stack.pop()\n"
        "        steps.append(make_step(stack, f\"pop() -> {popped}, 남은 stack={stack}\"))\n\n"
        "play_steps(steps, ncols=3)\n"
    ),
    "core_impl_code": (
        "from collections import deque\n\n\n"
        "def is_valid_parentheses(s):\n"
        "    \"\"\"스택으로 괄호 짝을 O(n)에 검사.\"\"\"\n"
        "    pairs = {')': '(', ']': '[', '}': '{'}\n"
        "    stack = []\n"
        "    for ch in s:\n"
        "        if ch in '([{':\n"
        "            stack.append(ch)\n"
        "        elif ch in ')]}':\n"
        "            if not stack or stack.pop() != pairs[ch]:\n"
        "                return False\n"
        "    return not stack\n\n\n"
        "q = deque([1, 2, 3])\n"
        "q.append(4)          # 뒤에 삽입: O(1)\n"
        "print(q.popleft())   # 앞에서 꺼냄: O(1) -> 1\n"
        "print(list(q))\n"
    ),
    "problems": [
        {
            "title": "올바른 괄호 문자열 판별",
            "fn_name": "solution_1",
            "statement_md": (
                "괄호 문자열 `s`(`()[]{}`로만 구성)가 주어질 때, 짝이 올바르게 맞으면 `True`, "
                "아니면 `False`를 반환하세요.\n\n"
                "여는 괄호는 스택에 쌓고, 닫는 괄호가 나오면 스택 top과 짝이 맞는지 확인하세요.\n\n"
                "- 제한사항: 0 <= len(s) <= 10,000"
            ),
            "stub": (
                "def solution_1(s):\n"
                "    # TODO: 스택을 이용해 괄호 짝이 올바른지 판별하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (("()[]{}",), True),
                (("(]",), False),
                (("([)]",), False),
                (("{[]}",), True),
                (("",), True),
            ],
            "solution_code": (
                "def solution_1(s):\n"
                "    pairs = {')': '(', ']': '[', '}': '{'}\n"
                "    stack = []\n"
                "    for ch in s:\n"
                "        if ch in '([{':\n"
                "            stack.append(ch)\n"
                "        elif ch in ')]}':\n"
                "            if not stack or stack.pop() != pairs[ch]:\n"
                "                return False\n"
                "    return not stack\n"
            ),
        },
        {
            "title": "프린터 대기 순서",
            "fn_name": "solution_2",
            "statement_md": (
                "인쇄 대기 문서들의 중요도 리스트 `priorities`와 확인하려는 문서의 위치 `location`(0-indexed)이 "
                "주어집니다. 큐의 맨 앞 문서를 꺼내어, 남은 문서 중 더 높은 중요도가 있으면 맨 뒤로 다시 보내고, "
                "없으면 인쇄합니다. `location`에 있던 문서가 몇 번째로 인쇄되는지 반환하세요.\n\n"
                "- 제한사항: 1 <= len(priorities) <= 100, 0 <= location < len(priorities)"
            ),
            "stub": (
                "from collections import deque\n\n\n"
                "def solution_2(priorities, location):\n"
                "    # TODO: 큐 시뮬레이션으로 location 문서가 몇 번째로 인쇄되는지 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([2, 1, 3, 2], 2), 1),
                (([1, 1, 9, 1, 1, 1], 0), 5),
                (([1], 0), 1),
            ],
            "solution_code": (
                "from collections import deque\n\n\n"
                "def solution_2(priorities, location):\n"
                "    queue = deque((i, p) for i, p in enumerate(priorities))\n"
                "    order = 0\n"
                "    while queue:\n"
                "        cur = queue.popleft()\n"
                "        if any(cur[1] < other[1] for other in queue):\n"
                "            queue.append(cur)\n"
                "        else:\n"
                "            order += 1\n"
                "            if cur[0] == location:\n"
                "                return order\n"
            ),
        },
    ],
}
