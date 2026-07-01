"""09. 슬라이딩 윈도우(Sliding Window)."""

TOPIC = {
    "id": "09_sliding_window",
    "title": "09. 슬라이딩 윈도우(Sliding Window)",
    "goal_md": (
        "- 고정 크기 윈도우가 배열을 미끄러지듯 이동하며 O(n)에 답을 구하는 원리를 이해한다\n"
        "- 조건에 따라 윈도우가 늘어나고 줄어드는 가변 크기 슬라이딩 윈도우를 익힌다\n"
        "- 투 포인터와의 차이(윈도우라는 '구간' 개념이 명시적으로 있음)를 정리한다"
    ),
    "recap_qa": [
        ("정렬된 배열에서 이분탐색으로 값을 찾을 때 시간복잡도는?", "O(log n)", "매번 절반씩 줄어들기 때문입니다."),
        ("'이 값이 답이 될 수 있는가'라는 단조 조건을 이용해 답의 범위 자체를 이분탐색하는 기법을 뭐라고 하나요?",
         "파라메트릭 서치", "Parametric Search라고 부릅니다."),
    ],
    "concept_md": (
        "**슬라이딩 윈도우**는 배열/문자열 위에서 일정한 구간(윈도우)을 유지하면서 오른쪽 끝을 늘리고 "
        "필요하면 왼쪽 끝을 줄이는 방식으로, 매번 처음부터 다시 계산하지 않고 O(n)에 답을 구하는 기법입니다.\n\n"
        "- **고정 크기 윈도우**: 크기 k가 고정. 오른쪽에 원소 하나를 더하고 왼쪽 원소 하나를 뺍니다 (예: 크기 k "
        "구간의 최대 합).\n"
        "- **가변 크기 윈도우**: 조건을 만족하는 동안 오른쪽을 늘리고, 조건이 깨지면 왼쪽을 줄입니다 (예: 중복 "
        "없는 가장 긴 부분 문자열).\n\n"
        "투 포인터(2강)와 개념이 비슷하지만, 슬라이딩 윈도우는 **'윈도우'라는 연속 구간**을 유지한다는 점이 "
        "더 명확합니다. 이중 for문으로 모든 구간을 다시 계산하면 O(n*k) 또는 O(n^2)이지만, 슬라이딩 윈도우는 "
        "구간이 이동할 때 차이만 갱신해 O(n)로 줄입니다."
    ),
    "viz_code": (
        "arr = [2, 1, 5, 1, 3, 2]\n"
        "k = 3\n"
        "steps = []\n"
        "window_sum = sum(arr[:k])\n"
        "steps.append(lambda ax, s=window_sum: draw_array(arr, highlight_range=(0, k - 1), title=f\"윈도우[0:{k}] 합={s}\", ax=ax))\n"
        "for i in range(1, len(arr) - k + 1):\n"
        "    window_sum += arr[i + k - 1] - arr[i - 1]\n"
        "    steps.append(lambda ax, i=i, s=window_sum: draw_array(arr, highlight_range=(i, i + k - 1), title=f\"윈도우[{i}:{i+k}] 합={s}\", ax=ax))\n\n"
        "play_steps(steps, ncols=3)\n"
    ),
    "core_impl_code": (
        "def max_sum_fixed_window(arr, k):\n"
        "    \"\"\"크기 k인 윈도우의 최대 합을 O(n)에 구한다.\"\"\"\n"
        "    window_sum = sum(arr[:k])\n"
        "    best = window_sum\n"
        "    for i in range(1, len(arr) - k + 1):\n"
        "        window_sum += arr[i + k - 1] - arr[i - 1]\n"
        "        best = max(best, window_sum)\n"
        "    return best\n\n\n"
        "def longest_unique_substring(s):\n"
        "    \"\"\"가변 크기 윈도우: 중복 문자가 생기면 왼쪽을 그 문자 다음으로 당긴다.\"\"\"\n"
        "    last_seen = {}\n"
        "    left = 0\n"
        "    best = 0\n"
        "    for right, ch in enumerate(s):\n"
        "        if ch in last_seen and last_seen[ch] >= left:\n"
        "            left = last_seen[ch] + 1\n"
        "        last_seen[ch] = right\n"
        "        best = max(best, right - left + 1)\n"
        "    return best\n\n\n"
        "print(max_sum_fixed_window([2, 1, 5, 1, 3, 2], 3))\n"
        "print(longest_unique_substring(\"abcabcbb\"))\n"
    ),
    "problems": [
        {
            "title": "고정 크기 윈도우 최대 합",
            "fn_name": "solution_1",
            "statement_md": (
                "정수 배열 `arr`과 정수 `k`가 주어질 때, 길이가 `k`인 연속 부분 배열의 합 중 최댓값을 "
                "반환하세요.\n\n"
                "- 제한사항: 1 <= k <= len(arr) <= 100,000"
            ),
            "stub": (
                "def solution_1(arr, k):\n"
                "    # TODO: 슬라이딩 윈도우로 크기 k 구간의 최대 합을 O(n)에 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([2, 1, 5, 1, 3, 2], 3), 9),
                (([1, 1, 1, 1], 2), 2),
                (([5], 1), 5),
            ],
            "solution_code": (
                "def solution_1(arr, k):\n"
                "    window_sum = sum(arr[:k])\n"
                "    best = window_sum\n"
                "    for i in range(1, len(arr) - k + 1):\n"
                "        window_sum += arr[i + k - 1] - arr[i - 1]\n"
                "        best = max(best, window_sum)\n"
                "    return best\n"
            ),
        },
        {
            "title": "중복 없는 가장 긴 부분 문자열",
            "fn_name": "solution_2",
            "statement_md": (
                "문자열 `s`가 주어질 때, 같은 문자가 반복되지 않는 가장 긴 부분 문자열의 길이를 반환하세요. "
                "예: `\"abcabcbb\"` -> `3` (`\"abc\"`).\n\n"
                "가변 크기 슬라이딩 윈도우: 오른쪽으로 한 글자씩 늘리다가, 이미 윈도우 안에 있던 문자를 다시 "
                "만나면 왼쪽 경계를 그 문자 바로 다음으로 당기세요.\n\n"
                "- 제한사항: 0 <= len(s) <= 100,000"
            ),
            "stub": (
                "def solution_2(s):\n"
                "    # TODO: 가변 크기 슬라이딩 윈도우로 중복 없는 가장 긴 부분 문자열의 길이를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (("abcabcbb",), 3),
                (("bbbbb",), 1),
                (("pwwkew",), 3),
                (("",), 0),
            ],
            "solution_code": (
                "def solution_2(s):\n"
                "    last_seen = {}\n"
                "    left = 0\n"
                "    best = 0\n"
                "    for right, ch in enumerate(s):\n"
                "        if ch in last_seen and last_seen[ch] >= left:\n"
                "            left = last_seen[ch] + 1\n"
                "        last_seen[ch] = right\n"
                "        best = max(best, right - left + 1)\n"
                "    return best\n"
            ),
        },
    ],
}
