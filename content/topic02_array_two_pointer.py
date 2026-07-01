"""02. 배열 기초와 투 포인터(Two Pointer)."""

TOPIC = {
    "id": "02_array_two_pointer",
    "title": "02. 배열 기초와 투 포인터(Two Pointer)",
    "goal_md": (
        "- 배열 인덱싱과 슬라이싱의 시간복잡도를 이해한다\n"
        "- 정렬된 배열에서 두 지점을 좁혀가며 푸는 투 포인터 기법을 익힌다\n"
        "- 브루트포스 O(n^2)를 투 포인터로 O(n)까지 줄여본다"
    ),
    "recap_qa": [
        ("중첩 for문(이중 반복문)으로 모든 쌍을 비교하면 시간복잡도는 보통 얼마인가요? (예: O(n))",
         "O(n^2)", "반복문이 2겹이면 곱해져서 n * n 만큼의 연산이 필요합니다."),
        ("배열에 누적합(prefix sum)을 미리 만들어두면 구간 합 질의 하나를 얼마 만에 처리할 수 있나요?",
         "O(1)", "미리 계산해둔 두 값을 빼기만 하면 되므로 상수 시간입니다."),
    ],
    "concept_md": (
        "배열은 인덱스로 O(1)에 접근할 수 있지만, 특정 값을 찾거나 조건을 만족하는 쌍을 찾을 때는 "
        "보통 순회가 필요합니다. **투 포인터**는 배열의 양 끝(혹은 두 지점)에 포인터를 두고, "
        "조건에 따라 포인터를 안쪽으로 좁혀가며 O(n)에 답을 찾는 기법입니다. 핵심 전제는 "
        "**정렬되어 있거나, 포인터를 한쪽으로만 움직여도 정답을 놓치지 않는 단조성**이 있다는 것입니다.\n\n"
        "- 시간복잡도: O(n) (정렬이 필요하면 정렬 비용 O(n log n)이 추가됨)\n"
        "- 언제 쓰나: 정렬된 배열에서 두 수의 합/차 찾기, 팰린드롬 판별, 컨테이너에 물 채우기 등\n"
        "- 언제 안 쓰나: 배열이 정렬되어 있지 않고 정렬 비용을 감수할 수 없는 경우, 인덱스 순서 자체가 "
        "중요한 경우"
    ),
    "viz_code": (
        "arr = [1, 2, 3, 5, 8, 13]\n"
        "target = 10\n"
        "l, r = 0, len(arr) - 1\n"
        "steps = []\n\n"
        "def make_step(l, r):\n"
        "    s = arr[l] + arr[r]\n"
        "    title = f\"l={l}, r={r} -> {arr[l]}+{arr[r]}={s} (목표={target})\"\n"
        "    return lambda ax, l=l, r=r, title=title: draw_array(arr, pointers={\"l\": l, \"r\": r}, title=title, ax=ax)\n\n"
        "while l < r:\n"
        "    steps.append(make_step(l, r))\n"
        "    s = arr[l] + arr[r]\n"
        "    if s == target:\n"
        "        break\n"
        "    elif s < target:\n"
        "        l += 1\n"
        "    else:\n"
        "        r -= 1\n\n"
        "play_steps(steps, ncols=2)\n"
    ),
    "core_impl_code": (
        "def two_sum_sorted(arr, target):\n"
        "    \"\"\"정렬된 배열에서 합이 target인 두 인덱스를 O(n)에 찾는다.\"\"\"\n"
        "    l, r = 0, len(arr) - 1\n"
        "    while l < r:\n"
        "        s = arr[l] + arr[r]\n"
        "        if s == target:\n"
        "            return (l, r)\n"
        "        elif s < target:\n"
        "            l += 1\n"
        "        else:\n"
        "            r -= 1\n"
        "    return None\n\n\n"
        "print(two_sum_sorted([1, 2, 3, 5, 8, 13], 10))\n"
    ),
    "problems": [
        {
            "title": "정렬된 배열에서 두 수의 합",
            "fn_name": "solution_1",
            "statement_md": (
                "오름차순으로 정렬된 정수 배열 `arr`과 정수 `target`이 주어질 때, `arr[i] + arr[j] == target`인 "
                "인덱스 쌍 `(i, j)` (i < j)를 하나 반환하세요. 정답은 항상 존재하고 유일합니다.\n\n"
                "이중 for문이면 O(n^2)이지만, 정렬되어 있으므로 양 끝에서 좁혀오는 투 포인터로 O(n)에 풀 수 있습니다.\n\n"
                "- 제한사항: 2 <= len(arr) <= 100,000, arr는 오름차순 정렬됨"
            ),
            "stub": (
                "def solution_1(arr, target):\n"
                "    # TODO: 투 포인터로 합이 target인 인덱스 쌍 (i, j)를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([1, 2, 3, 5, 8, 13], 10), (1, 4)),
                (([1, 3, 4, 6], 9), (1, 3)),
                (([2, 7, 11, 15], 9), (0, 1)),
            ],
            "solution_code": (
                "def solution_1(arr, target):\n"
                "    l, r = 0, len(arr) - 1\n"
                "    while l < r:\n"
                "        s = arr[l] + arr[r]\n"
                "        if s == target:\n"
                "            return (l, r)\n"
                "        elif s < target:\n"
                "            l += 1\n"
                "        else:\n"
                "            r -= 1\n"
                "    return None\n"
            ),
        },
        {
            "title": "팰린드롬 문자열 판별",
            "fn_name": "solution_2",
            "statement_md": (
                "문자열 `s`가 주어질 때, 영문자/숫자만 남기고(대소문자 구분 없이) 앞뒤로 읽어도 같은지 "
                "`True`/`False`로 반환하세요. 예: `\"A man a plan a canal Panama\"` -> `True`.\n\n"
                "문자열 양 끝에서 포인터를 좁혀오며 영문자/숫자가 아닌 문자는 건너뛰는 투 포인터로 O(n)에 풀 수 있습니다.\n\n"
                "- 제한사항: 0 <= len(s) <= 100,000"
            ),
            "stub": (
                "def solution_2(s):\n"
                "    # TODO: 영문자/숫자만 비교해서 팰린드롬이면 True를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (("A man a plan a canal Panama",), True),
                (("race a car",), False),
                (("",), True),
                (("0P",), False),
            ],
            "solution_code": (
                "def solution_2(s):\n"
                "    l, r = 0, len(s) - 1\n"
                "    while l < r:\n"
                "        while l < r and not s[l].isalnum():\n"
                "            l += 1\n"
                "        while l < r and not s[r].isalnum():\n"
                "            r -= 1\n"
                "        if s[l].lower() != s[r].lower():\n"
                "            return False\n"
                "        l += 1\n"
                "        r -= 1\n"
                "    return True\n"
            ),
        },
    ],
}
