"""01. 시간복잡도와 빅오 표기법."""

TOPIC = {
    "id": "01_bigO",
    "title": "01. 시간복잡도와 빅오(Big-O) 표기법",
    "goal_md": (
        "- 입력 크기에 따라 알고리즘의 실행 시간/메모리가 어떻게 늘어나는지 이해한다\n"
        "- O(1), O(log n), O(n), O(n log n), O(n^2), O(2^n)을 그림으로 비교한다\n"
        "- 같은 문제를 브루트포스와 최적화된 방법으로 풀어보며 체감한다"
    ),
    "recap_qa": None,
    "concept_md": (
        "**빅오 표기법**은 입력 크기 `n`이 커질 때 알고리즘의 연산 횟수(또는 메모리 사용량)가 "
        "얼마나 빠르게 늘어나는지를 나타내는 방법입니다. 상수배나 낮은 차수의 항은 무시하고, "
        "가장 지배적인 항만 남깁니다.\n\n"
        "| 표기 | 이름 | 예시 |\n"
        "|---|---|---|\n"
        "| O(1) | 상수 시간 | 배열 인덱스 접근 |\n"
        "| O(log n) | 로그 시간 | 이진 탐색 |\n"
        "| O(n) | 선형 시간 | 배열 한 번 순회 |\n"
        "| O(n log n) | 로그 선형 시간 | 병합 정렬, 퀵 정렬(평균) |\n"
        "| O(n^2) | 이차 시간 | 이중 for문, 버블 정렬 |\n"
        "| O(2^n) | 지수 시간 | 완전탐색(부분집합) |\n\n"
        "**언제 신경 써야 하나?** 코딩테스트에서 입력 크기가 `n <= 100,000`이면 O(n log n) 이하로, "
        "`n <= 1,000`이면 O(n^2)까지도 허용되는 경우가 많습니다. 시간제한(보통 1~2초)과 입력 크기를 보고 "
        "어떤 복잡도가 필요한지 역산하는 습관을 들이세요."
    ),
    "viz_code": (
        "import numpy as np\n\n"
        "ns = np.arange(1, 21)\n"
        "funcs = {\n"
        "    \"O(1)\": np.ones_like(ns, dtype=float),\n"
        "    \"O(log n)\": np.log2(ns),\n"
        "    \"O(n)\": ns.astype(float),\n"
        "    \"O(n log n)\": ns * np.log2(np.where(ns == 1, 2, ns)),\n"
        "    \"O(n^2)\": ns.astype(float) ** 2,\n"
        "    \"O(2^n)\": 2.0 ** ns,\n"
        "}\n"
        "fig, ax = plt.subplots(figsize=(7, 5))\n"
        "for label, ys in funcs.items():\n"
        "    ax.plot(ns, ys, marker=\"o\", label=label)\n"
        "ax.set_yscale(\"log\")\n"
        "ax.set_xlabel(\"입력 크기 n\")\n"
        "ax.set_ylabel(\"연산 횟수 (log scale)\")\n"
        "ax.set_title(\"입력 크기에 따른 대표적인 시간복잡도 비교\")\n"
        "ax.legend()\n"
        "plt.show()\n"
    ),
    "core_impl_code": (
        "def constant_time_example(arr):\n"
        "    \"\"\"O(1): 리스트 길이와 상관없이 항상 한 번의 연산.\"\"\"\n"
        "    return arr[0] if arr else None\n\n\n"
        "def linear_time_example(arr, target):\n"
        "    \"\"\"O(n): 최악의 경우 모든 원소를 한 번씩 확인.\"\"\"\n"
        "    for i, v in enumerate(arr):\n"
        "        if v == target:\n"
        "            return i\n"
        "    return -1\n\n\n"
        "def quadratic_time_example(arr):\n"
        "    \"\"\"O(n^2): 모든 쌍을 비교 (중복 쌍 개수 세기).\"\"\"\n"
        "    count = 0\n"
        "    for i in range(len(arr)):\n"
        "        for j in range(i + 1, len(arr)):\n"
        "            if arr[i] == arr[j]:\n"
        "                count += 1\n"
        "    return count\n\n\n"
        "for n in [10, 100, 1000]:\n"
        "    print(f\"n={n}: quadratic 비교 횟수 = {n * (n - 1) // 2:,}\")\n"
    ),
    "problems": [
        {
            "title": "쇼핑몰 구간 합 구하기",
            "fn_name": "solution_1",
            "statement_md": (
                "상품 가격 배열 `prices`와 질의 목록 `queries`(각 질의는 `(i, j)`, 둘 다 포함하는 구간)가 주어질 때, "
                "각 질의에 대해 `prices[i] + ... + prices[j]`를 구해 리스트로 반환하세요.\n\n"
                "질의마다 매번 반복문으로 더하면 O(n) x 질의 수만큼 걸립니다. 누적합(prefix sum) 배열을 "
                "미리 만들어두면 질의당 O(1)로 줄일 수 있습니다.\n\n"
                "- 제한사항: 1 <= len(prices) <= 100,000, 0 <= i <= j < len(prices)"
            ),
            "stub": (
                "def solution_1(prices, queries):\n"
                "    # TODO: 각 질의 구간 [i, j] (양끝 포함)의 합을 리스트로 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([3, 1, 4, 1, 5, 9, 2, 6], [(0, 2), (3, 5), (0, 7)]), [8, 15, 31]),
                (([5], [(0, 0)]), [5]),
                (([1, 2, 3, 4], [(1, 1), (0, 3)]), [2, 10]),
            ],
            "solution_code": (
                "def solution_1(prices, queries):\n"
                "    n = len(prices)\n"
                "    prefix = [0] * (n + 1)\n"
                "    for idx, p in enumerate(prices):\n"
                "        prefix[idx + 1] = prefix[idx] + p\n"
                "    return [prefix[j + 1] - prefix[i] for i, j in queries]\n"
            ),
        },
        {
            "title": "중복 회원번호 찾기",
            "fn_name": "solution_2",
            "statement_md": (
                "정수 배열 `numbers`가 주어질 때, 같은 값이 두 번 이상 등장하면 `True`, 아니면 `False`를 반환하세요.\n\n"
                "이중 for문으로 모든 쌍을 비교하면 O(n^2)입니다. 해시셋(set)에 지나온 값을 기록하면서 확인하면 "
                "평균 O(n)에 풀 수 있습니다.\n\n"
                "- 제한사항: 0 <= len(numbers) <= 100,000"
            ),
            "stub": (
                "def solution_2(numbers):\n"
                "    # TODO: 중복된 값이 있으면 True, 없으면 False를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([1, 2, 3, 4, 5],), False),
                (([1, 2, 3, 2, 5],), True),
                (([],), False),
                (([7, 7],), True),
            ],
            "solution_code": (
                "def solution_2(numbers):\n"
                "    seen = set()\n"
                "    for n in numbers:\n"
                "        if n in seen:\n"
                "            return True\n"
                "        seen.add(n)\n"
                "    return False\n"
            ),
        },
    ],
}
