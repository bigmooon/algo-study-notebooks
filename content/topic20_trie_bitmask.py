"""20. 트라이(Trie)와 비트마스킹(Bitmasking)."""

TOPIC = {
    "id": "20_trie_bitmask",
    "title": "20. 트라이(Trie)와 비트마스킹(Bitmasking)",
    "goal_md": (
        "- 트라이가 문자열들의 공통 접두사를 공유하는 트리임을 그림으로 확인한다\n"
        "- 정수의 각 비트로 집합을 표현하고 &, |, ^, <<, >>로 다루는 법을 익힌다\n"
        "- 트라이로 최소 고유 접두사 길이를, 비트마스크로 완전탐색을 구현해본다"
    ),
    "recap_qa": [
        ("Union-Find에서 find를 하며 지나온 노드들을 모두 루트에 바로 연결하는 최적화를 뭐라고 부르나요?",
         "경로 압축", "path compression이라고 부르며, 이후 find가 훨씬 빨라집니다."),
        ("경로 압축과 랭크 합치기를 함께 적용한 Union-Find의 find/union 시간복잡도는 사실상 어느 정도인가요?",
         "O(1)", "정확히는 역 아커만 함수지만 사실상 상수 시간으로 취급합니다."),
    ],
    "concept_md": (
        "**트라이(Trie, 접두사 트리)**는 문자열들을 한 글자씩 트리 형태로 저장해, 공통 접두사를 공유하게 "
        "만드는 자료구조입니다. 삽입/탐색 모두 O(문자열 길이)이며, 자동완성·사전 검색·최소 고유 접두사 "
        "찾기에 쓰입니다.\n\n"
        "**비트마스킹**은 정수 하나의 각 비트를 '포함/불포함' 같은 참거짓 정보로 써서 집합을 표현하는 "
        "기법입니다.\n\n"
        "| 연산 | 의미 |\n"
        "|---|---|\n"
        "| `mask \\| (1 << i)` | i번째 원소 추가 |\n"
        "| `mask & (1 << i)` | i번째 원소 포함 여부 확인 |\n"
        "| `mask & ~(1 << i)` | i번째 원소 제거 |\n"
        "| `for mask in range(1 << n)` | 원소 n개의 모든 부분집합(2^n개) 순회 |\n\n"
        "**언제 쓰나:** 원소 수가 적을 때(대략 n <= 20) '포함 여부 조합'을 통째로 정수 하나로 다뤄야 하는 "
        "완전탐색이나, 방문 상태를 압축해 DP 상태공간을 줄일 때(외판원 순회 등)."
    ),
    "viz_code": (
        "import networkx as nx\n\n"
        "words = [\"car\", \"cat\", \"card\", \"dog\"]\n\n"
        "class TrieNode:\n"
        "    def __init__(self):\n"
        "        self.children = {}\n\n"
        "root = TrieNode()\n"
        "G = nx.DiGraph()\n"
        "G.add_node(\"root\")\n"
        "node_id = {id(root): \"root\"}\n"
        "counter = [0]\n\n"
        "def insert(word):\n"
        "    node = root\n"
        "    path = \"root\"\n"
        "    for ch in word:\n"
        "        if ch not in node.children:\n"
        "            node.children[ch] = TrieNode()\n"
        "            counter[0] += 1\n"
        "            new_id = f\"n{counter[0]}\"\n"
        "            node_id[id(node.children[ch])] = new_id\n"
        "            G.add_node(new_id)\n"
        "            G.add_edge(path, new_id, label=ch)\n"
        "        node = node.children[ch]\n"
        "        path = node_id[id(node)]\n\n"
        "for w in words:\n"
        "    insert(w)\n\n"
        "pos = nx.spring_layout(G, seed=42)\n"
        "fig, ax = plt.subplots(figsize=(7, 5))\n"
        "nx.draw(G, pos, ax=ax, node_color=\"#9ecae1\", node_size=800, edgecolors=\"black\", arrows=True, with_labels=True, font_size=8)\n"
        "edge_labels = nx.get_edge_attributes(G, \"label\")\n"
        "nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax)\n"
        "ax.set_title(f\"Trie: {words}\")\n"
        "plt.show()\n"
    ),
    "core_impl_code": (
        "class TrieNode:\n"
        "    def __init__(self):\n"
        "        self.children = {}\n"
        "        self.is_end = False\n\n\n"
        "class Trie:\n"
        "    def __init__(self):\n"
        "        self.root = TrieNode()\n\n"
        "    def insert(self, word):\n"
        "        node = self.root\n"
        "        for ch in word:\n"
        "            node = node.children.setdefault(ch, TrieNode())\n"
        "        node.is_end = True\n\n"
        "    def search(self, word):\n"
        "        node = self.root\n"
        "        for ch in word:\n"
        "            if ch not in node.children:\n"
        "                return False\n"
        "            node = node.children[ch]\n"
        "        return node.is_end\n\n\n"
        "trie = Trie()\n"
        "for w in [\"car\", \"cat\", \"card\"]:\n"
        "    trie.insert(w)\n"
        "print(trie.search(\"car\"), trie.search(\"ca\"))\n\n"
        "n = 4\n"
        "for mask in range(1 << n):\n"
        "    subset = [i for i in range(n) if mask & (1 << i)]\n"
        "    print(bin(mask), subset)\n"
    ),
    "problems": [
        {
            "title": "최소 고유 접두사 길이 합",
            "fn_name": "solution_1",
            "statement_md": (
                "문자열 리스트 `words`가 주어집니다. 각 단어를 다른 단어들과 구별하는 데 필요한 **최소 "
                "접두사 길이**(그 접두사를 가진 단어가 자기 자신뿐이 될 때까지의 길이, 끝까지 가도 겹치면 "
                "전체 길이)의 합을 반환하세요. 예: `[\"go\", \"gone\", \"guild\"]`에서 `\"gone\"`은 `\"gon\"`까지만 "
                "봐도 유일하므로 3.\n\n"
                "트라이를 만들며 각 노드를 지나는 단어 수(카운트)를 세어두고, 그 카운트가 1이 되는 순간의 "
                "깊이를 구하세요.\n\n"
                "- 제한사항: 1 <= len(words) <= 10,000"
            ),
            "stub": (
                "def solution_1(words):\n"
                "    # TODO: 트라이의 각 노드에 지나는 단어 수를 세어, 카운트가 1이 되는 깊이(없으면 전체 길이)의 합을 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                ((["go", "gone", "guild"],), 7),
                ((["abc"],), 1),
                ((["ab", "ac"],), 4),
            ],
            "solution_code": (
                "def solution_1(words):\n"
                "    root = {}\n\n"
                "    def insert(word):\n"
                "        node = root\n"
                "        for ch in word:\n"
                "            if ch not in node:\n"
                "                node[ch] = {\"count\": 0, \"next\": {}}\n"
                "            node[ch][\"count\"] += 1\n"
                "            node = node[ch][\"next\"]\n\n"
                "    for w in words:\n"
                "        insert(w)\n\n"
                "    total = 0\n"
                "    for w in words:\n"
                "        node = root\n"
                "        length = 0\n"
                "        for ch in w:\n"
                "            length += 1\n"
                "            count = node[ch][\"count\"]\n"
                "            node = node[ch][\"next\"]\n"
                "            if count == 1:\n"
                "                break\n"
                "        total += length\n"
                "    return total\n"
            ),
        },
        {
            "title": "타겟 넘버 (비트마스크로 다시 풀기)",
            "fn_name": "solution_2",
            "statement_md": (
                "14강에서 백트래킹으로 풀었던 '타겟 넘버'를 이번엔 **비트마스크 완전탐색**으로 풀어보세요. "
                "`numbers`의 각 숫자에 `+`/`-` 부호를 붙여 `target`을 만드는 경우의 수를 반환하세요.\n\n"
                "길이 `n`인 배열이면 `0`부터 `2^n - 1`까지의 `mask`를 순회하며, i번째 비트가 켜져 있으면 "
                "`+numbers[i]`, 꺼져 있으면 `-numbers[i]`로 계산하세요.\n\n"
                "- 제한사항: 1 <= len(numbers) <= 20"
            ),
            "stub": (
                "def solution_2(numbers, target):\n"
                "    # TODO: 0~2^n-1의 모든 mask를 순회하며 비트로 +/- 조합을 만들어 target인 경우의 수를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([1, 1, 1, 1, 1], 3), 5),
                (([4, 1, 2, 1], 4), 2),
            ],
            "solution_code": (
                "def solution_2(numbers, target):\n"
                "    n = len(numbers)\n"
                "    count = 0\n"
                "    for mask in range(1 << n):\n"
                "        total = 0\n"
                "        for i in range(n):\n"
                "            if mask & (1 << i):\n"
                "                total += numbers[i]\n"
                "            else:\n"
                "                total -= numbers[i]\n"
                "        if total == target:\n"
                "            count += 1\n"
                "    return count\n"
            ),
        },
    ],
}
