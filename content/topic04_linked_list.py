"""04. 연결리스트(Linked List)."""

TOPIC = {
    "id": "04_linked_list",
    "title": "04. 연결리스트(Linked List)",
    "goal_md": (
        "- 배열과 연결리스트의 접근/삽입/삭제 시간복잡도 차이를 이해한다\n"
        "- 포인터(prev/curr/next)를 조작해 연결리스트를 뒤집는 과정을 그림으로 따라간다\n"
        "- 두 포인터(느린/빠른)로 사이클을 판별하는 플로이드 알고리즘을 익힌다"
    ),
    "recap_qa": [
        ("나중에 넣은 것이 먼저 나오는 자료구조는 무엇인가요?", "스택", "LIFO 구조인 스택입니다."),
        ("먼저 넣은 것이 먼저 나오는 자료구조는 무엇인가요?", "큐", "FIFO 구조인 큐입니다."),
    ],
    "concept_md": (
        "**연결리스트**는 각 노드가 값(`val`)과 다음 노드를 가리키는 포인터(`next`)로 이루어진 구조입니다. "
        "배열과 비교하면:\n\n"
        "| 연산 | 배열 | 연결리스트 |\n"
        "|---|---|---|\n"
        "| 인덱스 접근 | O(1) | O(n) |\n"
        "| 맨 앞 삽입/삭제 | O(n) | O(1) |\n"
        "| 중간 삽입/삭제(노드를 이미 알 때) | O(n) | O(1) |\n\n"
        "**언제 쓰나:** 삽입/삭제가 잦고 순차 접근만 필요할 때. **언제 안 쓰나:** 임의 인덱스 접근이 잦을 때(배열이 낫습니다).\n\n"
        "대표 기법: 포인터 3개(`prev`, `curr`, `next`)로 리스트를 뒤집기, 두 포인터(느린 1칸/빠른 2칸)로 사이클 판별(플로이드 알고리즘)."
    ),
    "viz_code": (
        "values = [1, 2, 3, 4]\n"
        "n = len(values)\n"
        "steps = [lambda ax: draw_array(values, title=\"원본: \" + \" -> \".join(map(str, values)), ax=ax)]\n\n"
        "for k in range(1, n + 1):\n"
        "    reversed_part = values[:k][::-1]\n"
        "    remaining = values[k:]\n"
        "    order = reversed_part + remaining\n"
        "    title = f\"{k}단계: 뒤집힌 부분 {reversed_part} + 남은 부분 {remaining}\"\n"
        "    steps.append(lambda ax, order=order, title=title: draw_array(order, title=title, ax=ax))\n\n"
        "play_steps(steps, ncols=2)\n"
    ),
    "core_impl_code": (
        "def reverse_linked_list(head):\n"
        "    \"\"\"prev/curr/next 세 포인터로 연결리스트를 O(n)에 뒤집는다.\"\"\"\n"
        "    prev = None\n"
        "    curr = head\n"
        "    while curr:\n"
        "        nxt = curr.next\n"
        "        curr.next = prev\n"
        "        prev = curr\n"
        "        curr = nxt\n"
        "    return prev\n\n\n"
        "head = build_linked_list([1, 2, 3, 4])\n"
        "reversed_head = reverse_linked_list(head)\n"
        "print(linked_list_to_list(reversed_head))\n"
    ),
    "problems": [
        {
            "title": "연결리스트 뒤집기",
            "fn_name": "solution_1",
            "statement_md": (
                "정수 리스트 `values`가 주어지면, 이를 연결리스트로 만든 뒤 뒤집어서 다시 파이썬 리스트로 "
                "반환하세요. `build_linked_list`, `linked_list_to_list`, `Node`를 사용할 수 있습니다.\n\n"
                "- 제한사항: 0 <= len(values) <= 100,000"
            ),
            "stub": (
                "def solution_1(values):\n"
                "    # TODO: 연결리스트로 변환 -> prev/curr/next로 뒤집기 -> 다시 리스트로 반환\n"
                "    pass\n"
            ),
            "cases": [
                (([1, 2, 3, 4, 5],), [5, 4, 3, 2, 1]),
                (([],), []),
                (([1],), [1]),
            ],
            "solution_code": (
                "def solution_1(values):\n"
                "    head = build_linked_list(values)\n"
                "    prev = None\n"
                "    curr = head\n"
                "    while curr:\n"
                "        nxt = curr.next\n"
                "        curr.next = prev\n"
                "        prev = curr\n"
                "        curr = nxt\n"
                "    return linked_list_to_list(prev)\n"
            ),
        },
        {
            "title": "사이클 있는 연결리스트 판별",
            "fn_name": "solution_2",
            "statement_md": (
                "정수 리스트 `values`와 정수 `pos`가 주어집니다. `values`로 연결리스트를 만들고, "
                "`pos`가 -1이 아니면 마지막 노드의 `next`를 `pos` 인덱스의 노드로 연결해 사이클을 "
                "만듭니다. 이 연결리스트에 사이클이 있는지 `True`/`False`로 반환하세요.\n\n"
                "느린 포인터(1칸씩)와 빠른 포인터(2칸씩)를 동시에 움직여, 둘이 만나면 사이클이 있는 것입니다.\n\n"
                "- 제한사항: 0 <= len(values) <= 10,000, -1 <= pos < len(values)"
            ),
            "stub": (
                "def solution_2(values, pos):\n"
                "    # TODO: values+pos로 연결리스트(사이클 포함 가능)를 만들고\n"
                "    # 느린/빠른 포인터로 사이클 여부를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([3, 2, 0, -4], 1), True),
                (([1, 2], 0), True),
                (([1], -1), False),
                (([1, 2, 3], -1), False),
            ],
            "solution_code": (
                "def solution_2(values, pos):\n"
                "    if not values:\n"
                "        return False\n"
                "    nodes = [Node(v) for v in values]\n"
                "    for i in range(len(nodes) - 1):\n"
                "        nodes[i].next = nodes[i + 1]\n"
                "    if pos != -1:\n"
                "        nodes[-1].next = nodes[pos]\n"
                "    slow = fast = nodes[0]\n"
                "    while fast and fast.next:\n"
                "        slow = slow.next\n"
                "        fast = fast.next.next\n"
                "        if slow is fast:\n"
                "            return True\n"
                "    return False\n"
            ),
        },
    ],
}
