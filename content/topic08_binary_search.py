"""08. 이진 탐색(Binary Search)과 파라메트릭 서치."""

TOPIC = {
    "id": "08_binary_search",
    "title": "08. 이진 탐색(Binary Search)",
    "goal_md": (
        "- 정렬된 배열에서 lo/mid/hi를 좁혀가며 O(log n)에 값을 찾는 원리를 이해한다\n"
        "- '값 찾기'뿐 아니라 '답이 될 수 있는 범위'를 이분탐색하는 파라메트릭 서치를 익힌다\n"
        "- 카카오 기출 '입국심사' 스타일 문제로 파라메트릭 서치를 연습한다"
    ),
    "recap_qa": [
        ("병합 정렬과 퀵 정렬처럼 큰 문제를 반으로 나눠 재귀적으로 해결하는 전략을 뭐라고 부르나요?",
         "분할정복", "Divide and Conquer, 문제를 나누고(divide) 각각 해결한 뒤 합칩니다(conquer)."),
        ("값이 같은 원소들의 원래 순서를 그대로 유지하는 정렬 방식을 뭐라고 부르나요?",
         "안정 정렬", "안정 정렬(stable sort)은 동점 원소의 상대 순서를 바꾸지 않습니다."),
    ],
    "concept_md": (
        "**이진 탐색**은 정렬된 배열에서 탐색 범위를 절반씩 줄여가며 O(log n)에 값을 찾는 방법입니다. "
        "`lo`, `hi` 두 경계와 중간 지점 `mid`를 이용해, `arr[mid]`와 목표값을 비교하며 범위를 좁힙니다.\n\n"
        "- 시간복잡도: O(log n) (전제조건: 배열이 정렬되어 있어야 함)\n"
        "- 언제 쓰나: 정렬된 데이터에서 값/경계 찾기, 또는 **'답이 커질수록(작아질수록) 조건 만족 여부가 단조롭게 바뀌는' 문제**\n\n"
        "**파라메트릭 서치**는 '이 값이 답이 될 수 있는가?'를 판별하는 함수가 단조성을 가질 때, 그 판별 함수를 "
        "이용해 답이 될 수 있는 값 자체를 이분탐색으로 찾는 기법입니다. 배열이 아니라 **정답 후보의 범위**를 "
        "절반씩 좁혀나간다는 점이 핵심입니다."
    ),
    "viz_code": (
        "arr = [1, 3, 5, 7, 9, 11, 13, 15, 17]\n"
        "target = 13\n"
        "lo, hi = 0, len(arr) - 1\n"
        "steps = []\n"
        "while lo <= hi:\n"
        "    mid = (lo + hi) // 2\n"
        "    title = f\"lo={lo}, mid={mid}(값={arr[mid]}), hi={hi}\"\n"
        "    steps.append(lambda ax, lo=lo, mid=mid, hi=hi, title=title: draw_array(arr, pointers={\"lo\": lo, \"mid\": mid, \"hi\": hi}, title=title, ax=ax))\n"
        "    if arr[mid] == target:\n"
        "        break\n"
        "    elif arr[mid] < target:\n"
        "        lo = mid + 1\n"
        "    else:\n"
        "        hi = mid - 1\n\n"
        "play_steps(steps, ncols=2)\n"
    ),
    "core_impl_code": (
        "def binary_search(arr, target):\n"
        "    \"\"\"정렬된 배열에서 target의 인덱스를 O(log n)에 찾는다. 없으면 -1.\"\"\"\n"
        "    lo, hi = 0, len(arr) - 1\n"
        "    while lo <= hi:\n"
        "        mid = (lo + hi) // 2\n"
        "        if arr[mid] == target:\n"
        "            return mid\n"
        "        elif arr[mid] < target:\n"
        "            lo = mid + 1\n"
        "        else:\n"
        "            hi = mid - 1\n"
        "    return -1\n\n\n"
        "def lower_bound(arr, target):\n"
        "    \"\"\"target 이상인 첫 인덱스 (파이썬 bisect.bisect_left와 동일한 개념).\"\"\"\n"
        "    lo, hi = 0, len(arr)\n"
        "    while lo < hi:\n"
        "        mid = (lo + hi) // 2\n"
        "        if arr[mid] < target:\n"
        "            lo = mid + 1\n"
        "        else:\n"
        "            hi = mid\n"
        "    return lo\n\n\n"
        "print(binary_search([1, 3, 5, 7, 9], 7))\n"
        "print(lower_bound([1, 3, 3, 3, 7], 3))\n"
    ),
    "problems": [
        {
            "title": "이진 탐색으로 값 찾기",
            "fn_name": "solution_1",
            "statement_md": (
                "오름차순 정렬된 정수 배열 `arr`과 정수 `target`이 주어질 때, `target`의 인덱스를 반환하세요. "
                "없으면 `-1`을 반환하세요.\n\n"
                "- 제한사항: 0 <= len(arr) <= 1,000,000"
            ),
            "stub": (
                "def solution_1(arr, target):\n"
                "    # TODO: lo, hi를 좁혀가며 이진 탐색으로 target의 인덱스를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([1, 3, 5, 7, 9, 11], 7), 3),
                (([1, 3, 5, 7, 9, 11], 4), -1),
                (([1], 1), 0),
                (([], 5), -1),
            ],
            "solution_code": (
                "def solution_1(arr, target):\n"
                "    lo, hi = 0, len(arr) - 1\n"
                "    while lo <= hi:\n"
                "        mid = (lo + hi) // 2\n"
                "        if arr[mid] == target:\n"
                "            return mid\n"
                "        elif arr[mid] < target:\n"
                "            lo = mid + 1\n"
                "        else:\n"
                "            hi = mid - 1\n"
                "    return -1\n"
            ),
        },
        {
            "title": "입국심사 (파라메트릭 서치)",
            "fn_name": "solution_2",
            "statement_md": (
                "공항에는 `n`명이 심사를 기다리고 있고, 심사관마다 한 명을 심사하는 데 걸리는 시간이 담긴 "
                "배열 `times`가 주어집니다. 모든 심사관이 동시에 심사를 시작할 때, `n`명 모두의 심사를 마치는 "
                "**최소 시간**을 반환하세요.\n\n"
                "'시간 T 안에 n명을 다 심사할 수 있는가?'는 T가 커질수록 점점 쉬워지는(단조로운) 조건입니다. "
                "이 성질을 이용해 T 자체를 이분탐색하세요. (시간 T 동안 심사관 i는 `T // times[i]`명을 처리)\n\n"
                "- 제한사항: 1 <= n <= 1,000,000,000, 1 <= len(times) <= 100,000, 1 <= times[i] <= 1,000,000,000"
            ),
            "stub": (
                "def solution_2(n, times):\n"
                "    # TODO: 시간 T를 이분탐색하며 sum(T // t for t in times) >= n을 만족하는 최소 T를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((6, [7, 10]), 28),
                ((1, [5]), 5),
            ],
            "solution_code": (
                "def solution_2(n, times):\n"
                "    lo, hi = 1, max(times) * n\n"
                "    while lo < hi:\n"
                "        mid = (lo + hi) // 2\n"
                "        cnt = sum(mid // t for t in times)\n"
                "        if cnt >= n:\n"
                "            hi = mid\n"
                "        else:\n"
                "            lo = mid + 1\n"
                "    return lo\n"
            ),
        },
    ],
}
