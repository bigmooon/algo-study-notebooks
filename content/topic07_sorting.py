"""07. 정렬(Sorting) — 6종 정렬 알고리즘."""

TOPIC = {
    "id": "07_sorting",
    "title": "07. 정렬(Sorting) 6종 비교",
    "goal_md": (
        "- 버블/선택/삽입 정렬(O(n^2))과 병합/퀵/힙 정렬(O(n log n))의 차이를 이해한다\n"
        "- 버블 정렬이 배열을 정렬해가는 과정을 그림으로 따라간다\n"
        "- 정렬의 안정성(stability) 개념과, 커스텀 비교 기준으로 정렬하는 카카오식 문제를 풀어본다"
    ),
    "recap_qa": [
        ("재귀 함수가 반드시 가져야 하는, 더 쪼개지지 않을 때 바로 답을 반환하는 부분을 뭐라고 부르나요? (영어로)",
         "base case", "base case(종료 조건)가 없으면 무한 재귀에 빠집니다."),
        ("메모이제이션 없이 순수 재귀로 구현한 피보나치 함수의 시간복잡도는?",
         "O(2^n)", "같은 부분 문제를 중복 계산하기 때문에 지수 시간이 걸립니다."),
    ],
    "concept_md": (
        "| 정렬 | 평균 | 최악 | 안정성 | 한 줄 요약 |\n"
        "|---|---|---|---|---|\n"
        "| 버블 정렬 | O(n^2) | O(n^2) | 안정 | 인접한 두 원소를 계속 비교/교환 |\n"
        "| 선택 정렬 | O(n^2) | O(n^2) | 불안정 | 매번 최솟값을 찾아 앞으로 보냄 |\n"
        "| 삽입 정렬 | O(n^2) | O(n^2) | 안정 | 이미 정렬된 부분에 하나씩 끼워넣음 |\n"
        "| 병합 정렬 | O(n log n) | O(n log n) | 안정 | 반으로 나눠 정렬 후 병합(분할정복) |\n"
        "| 퀵 정렬 | O(n log n) | O(n^2) | 불안정 | 피벗 기준으로 나눠 재귀 정렬 |\n"
        "| 힙 정렬 | O(n log n) | O(n log n) | 불안정 | 힙(11강)에서 최솟값을 계속 꺼냄 |\n\n"
        "**안정 정렬**은 값이 같은 원소들의 원래 순서를 유지합니다(예: 학생을 성적순 정렬해도 이름 가나다순은 유지). "
        "코딩테스트에서는 파이썬 내장 `sorted()`(팀소트, O(n log n), 안정 정렬)를 그대로 써도 되지만, "
        "**직접 구현할 줄 아는지**와 **커스텀 정렬 기준(비교 함수)을 만들 줄 아는지**가 자주 나옵니다."
    ),
    "viz_code": (
        "arr = [5, 3, 8, 4, 2]\n"
        "a = list(arr)\n"
        "steps = [lambda ax, state=list(a): draw_array(state, title=f\"시작: {state}\", ax=ax)]\n"
        "n = len(a)\n"
        "for i in range(n):\n"
        "    for j in range(n - i - 1):\n"
        "        title = f\"비교: a[{j}]={a[j]} vs a[{j+1}]={a[j+1]}\"\n"
        "        steps.append(lambda ax, state=list(a), j=j, title=title: draw_array(state, pointers={\"j\": j, \"j+1\": j + 1}, title=title, ax=ax))\n"
        "        if a[j] > a[j + 1]:\n"
        "            a[j], a[j + 1] = a[j + 1], a[j]\n"
        "            steps.append(lambda ax, state=list(a): draw_array(state, title=f\"교환 -> {state}\", ax=ax))\n\n"
        "play_steps(steps, ncols=3, figsize_per=(2.6, 2.4))\n"
    ),
    "core_impl_code": (
        "def bubble_sort(arr):\n"
        "    a = list(arr)\n"
        "    n = len(a)\n"
        "    for i in range(n):\n"
        "        for j in range(n - i - 1):\n"
        "            if a[j] > a[j + 1]:\n"
        "                a[j], a[j + 1] = a[j + 1], a[j]\n"
        "    return a\n\n\n"
        "def selection_sort(arr):\n"
        "    a = list(arr)\n"
        "    n = len(a)\n"
        "    for i in range(n):\n"
        "        min_idx = i\n"
        "        for j in range(i + 1, n):\n"
        "            if a[j] < a[min_idx]:\n"
        "                min_idx = j\n"
        "        a[i], a[min_idx] = a[min_idx], a[i]\n"
        "    return a\n\n\n"
        "def insertion_sort(arr):\n"
        "    a = list(arr)\n"
        "    for i in range(1, len(a)):\n"
        "        key = a[i]\n"
        "        j = i - 1\n"
        "        while j >= 0 and a[j] > key:\n"
        "            a[j + 1] = a[j]\n"
        "            j -= 1\n"
        "        a[j + 1] = key\n"
        "    return a\n\n\n"
        "def merge_sort(arr):\n"
        "    if len(arr) <= 1:\n"
        "        return list(arr)\n"
        "    mid = len(arr) // 2\n"
        "    left, right = merge_sort(arr[:mid]), merge_sort(arr[mid:])\n"
        "    merged, i, j = [], 0, 0\n"
        "    while i < len(left) and j < len(right):\n"
        "        if left[i] <= right[j]:\n"
        "            merged.append(left[i]); i += 1\n"
        "        else:\n"
        "            merged.append(right[j]); j += 1\n"
        "    merged.extend(left[i:]); merged.extend(right[j:])\n"
        "    return merged\n\n\n"
        "def quick_sort(arr):\n"
        "    a = list(arr)\n\n"
        "    def _quick(lo, hi):\n"
        "        if lo >= hi:\n"
        "            return\n"
        "        pivot, i = a[hi], lo\n"
        "        for j in range(lo, hi):\n"
        "            if a[j] < pivot:\n"
        "                a[i], a[j] = a[j], a[i]\n"
        "                i += 1\n"
        "        a[i], a[hi] = a[hi], a[i]\n"
        "        _quick(lo, i - 1)\n"
        "        _quick(i + 1, hi)\n\n"
        "    _quick(0, len(a) - 1)\n"
        "    return a\n\n\n"
        "def heap_sort(arr):\n"
        "    import heapq\n"
        "    h = list(arr)\n"
        "    heapq.heapify(h)\n"
        "    return [heapq.heappop(h) for _ in range(len(h))]\n\n\n"
        "sample = [5, 3, 8, 4, 2, 9, 1]\n"
        "print(bubble_sort(sample), selection_sort(sample), insertion_sort(sample))\n"
        "print(merge_sort(sample), quick_sort(sample), heap_sort(sample))\n"
    ),
    "problems": [
        {
            "title": "병합 정렬 직접 구현하기",
            "fn_name": "solution_1",
            "statement_md": (
                "정수 배열 `arr`을 병합 정렬(분할정복: 반으로 나눠 각각 정렬 후 합치기)로 오름차순 정렬해 "
                "반환하세요. (내장 `sorted()`를 그대로 쓰지 말고 분할정복 로직을 직접 작성하세요.)\n\n"
                "- 제한사항: 0 <= len(arr) <= 100,000"
            ),
            "stub": (
                "def solution_1(arr):\n"
                "    # TODO: 병합 정렬로 오름차순 정렬된 리스트를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([5, 3, 8, 4, 2],), [2, 3, 4, 5, 8]),
                (([],), []),
                (([1],), [1]),
                (([3, 3, 1, 2],), [1, 2, 3, 3]),
            ],
            "solution_code": (
                "def solution_1(arr):\n"
                "    if len(arr) <= 1:\n"
                "        return list(arr)\n"
                "    mid = len(arr) // 2\n"
                "    left, right = solution_1(arr[:mid]), solution_1(arr[mid:])\n"
                "    merged, i, j = [], 0, 0\n"
                "    while i < len(left) and j < len(right):\n"
                "        if left[i] <= right[j]:\n"
                "            merged.append(left[i]); i += 1\n"
                "        else:\n"
                "            merged.append(right[j]); j += 1\n"
                "    merged.extend(left[i:]); merged.extend(right[j:])\n"
                "    return merged\n"
            ),
        },
        {
            "title": "가장 큰 수 만들기",
            "fn_name": "solution_2",
            "statement_md": (
                "0 이상의 정수가 담긴 배열 `numbers`의 각 원소를 이어붙여 만들 수 있는 가장 큰 수를 문자열로 "
                "반환하세요. 예: `[6, 10, 2]` -> `\"6210\"`.\n\n"
                "일반적인 숫자 크기 비교가 아니라, `a+b`와 `b+a` 중 어느 쪽이 더 큰 문자열인지로 정렬 기준을 "
                "만들어야 합니다(`functools.cmp_to_key` 활용).\n\n"
                "- 제한사항: 1 <= len(numbers) <= 100,000, 0 <= numbers[i] <= 1,000"
            ),
            "stub": (
                "from functools import cmp_to_key\n\n\n"
                "def solution_2(numbers):\n"
                "    # TODO: a+b vs b+a 비교로 정렬한 뒤 이어붙여 가장 큰 수 문자열을 반환하세요.\n"
                "    # (0으로만 이루어진 경우 \"0\"이 되도록 주의)\n"
                "    pass\n"
            ),
            "cases": [
                (([6, 10, 2],), "6210"),
                (([3, 30, 34, 5, 9],), "9534330"),
                (([0, 0],), "0"),
            ],
            "solution_code": (
                "from functools import cmp_to_key\n\n\n"
                "def solution_2(numbers):\n"
                "    strs = list(map(str, numbers))\n"
                "    strs.sort(key=cmp_to_key(lambda a, b: int(b + a) - int(a + b)))\n"
                "    return str(int(\"\".join(strs)))\n"
            ),
        },
    ],
}
