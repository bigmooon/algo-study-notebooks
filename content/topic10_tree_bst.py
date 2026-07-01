"""10. 트리(Tree)와 이진 탐색 트리(BST)."""

TOPIC = {
    "id": "10_tree_bst",
    "title": "10. 트리(Tree)와 이진 탐색 트리(BST)",
    "goal_md": (
        "- 트리 용어(루트/리프/부모/자식/높이/깊이)와 이진트리를 이해한다\n"
        "- BST(왼쪽 < 루트 < 오른쪽)에 값을 삽입하는 과정을 그림으로 따라간다\n"
        "- 전위/중위/후위 순회와, BST의 중위 순회가 항상 정렬된 결과임을 확인한다"
    ),
    "recap_qa": [
        ("가변 크기 슬라이딩 윈도우에서 조건이 깨지면(예: 중복 문자 발생) 보통 어느 쪽 경계를 움직여 조절하나요? (왼쪽/오른쪽)",
         "왼쪽", "오른쪽은 계속 늘리고, 조건이 깨지면 왼쪽을 당겨서 좁힙니다."),
        ("고정 크기 k인 슬라이딩 윈도우로 구간 합의 최댓값을 구하는 전체 시간복잡도는?",
         "O(n)", "매번 새로 더하지 않고 차이만 갱신하므로 O(n)입니다."),
    ],
    "concept_md": (
        "**트리**는 노드들이 부모-자식 관계로 계층적으로 연결된 자료구조입니다(사이클 없음). "
        "가장 위 노드를 **루트**, 자식이 없는 노드를 **리프**라고 합니다. **이진트리**는 각 노드가 자식을 "
        "최대 2개(왼쪽/오른쪽)까지 가질 수 있는 트리입니다.\n\n"
        "**이진 탐색 트리(BST)**는 모든 노드에 대해 `왼쪽 서브트리의 모든 값 < 노드 값 < 오른쪽 서브트리의 "
        "모든 값`을 만족합니다. 이 덕분에 탐색/삽입/삭제가 평균 O(log n)입니다(단, 한쪽으로 치우친 "
        "편향 트리가 되면 최악 O(n)까지 느려질 수 있음).\n\n"
        "**트리 순회 3종:**\n"
        "- 전위(preorder): 노드 -> 왼쪽 -> 오른쪽\n"
        "- 중위(inorder): 왼쪽 -> 노드 -> 오른쪽 (**BST에서는 항상 오름차순 정렬 결과!**)\n"
        "- 후위(postorder): 왼쪽 -> 오른쪽 -> 노드"
    ),
    "viz_code": (
        "import copy\n\n"
        "values = [8, 3, 10, 1, 6, 14, 4, 7, 13]\n\n"
        "def insert_bst(root, val):\n"
        "    if root is None:\n"
        "        return TreeNode(val)\n"
        "    if val < root.val:\n"
        "        root.left = insert_bst(root.left, val)\n"
        "    else:\n"
        "        root.right = insert_bst(root.right, val)\n"
        "    return root\n\n"
        "root = None\n"
        "steps = []\n"
        "for v in values:\n"
        "    root = insert_bst(root, v)\n"
        "    snap = copy.deepcopy(root)\n"
        "    steps.append(lambda ax, snap=snap, v=v: draw_tree(snap, highlight={v}, title=f\"{v} 삽입 후\", ax=ax))\n\n"
        "play_steps(steps, ncols=3, figsize_per=(3, 2.6))\n"
    ),
    "core_impl_code": (
        "def bst_insert(root, val):\n"
        "    if root is None:\n"
        "        return TreeNode(val)\n"
        "    if val < root.val:\n"
        "        root.left = bst_insert(root.left, val)\n"
        "    else:\n"
        "        root.right = bst_insert(root.right, val)\n"
        "    return root\n\n\n"
        "def bst_search(root, val):\n"
        "    if root is None:\n"
        "        return False\n"
        "    if root.val == val:\n"
        "        return True\n"
        "    return bst_search(root.left, val) if val < root.val else bst_search(root.right, val)\n\n\n"
        "def inorder(root, out=None):\n"
        "    if out is None:\n"
        "        out = []\n"
        "    if root:\n"
        "        inorder(root.left, out)\n"
        "        out.append(root.val)\n"
        "        inorder(root.right, out)\n"
        "    return out\n\n\n"
        "root = build_bst([8, 3, 10, 1, 6, 14, 4, 7, 13])\n"
        "print(\"중위 순회(항상 정렬됨):\", inorder(root))\n"
        "print(\"6 탐색:\", bst_search(root, 6))\n"
    ),
    "problems": [
        {
            "title": "BST 중위 순회로 정렬하기",
            "fn_name": "solution_1",
            "statement_md": (
                "정수 리스트 `values`를 순서대로 BST에 삽입한 뒤, 중위 순회 결과를 리스트로 반환하세요. "
                "(BST의 중위 순회는 항상 오름차순 정렬 결과가 됩니다.)\n\n"
                "- 제한사항: 0 <= len(values) <= 10,000"
            ),
            "stub": (
                "def solution_1(values):\n"
                "    # TODO: BST를 만들고 중위 순회 결과를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([8, 3, 10, 1, 6, 14, 4, 7, 13],), [1, 3, 4, 6, 7, 8, 10, 13, 14]),
                (([5, 3, 8],), [3, 5, 8]),
                (([1],), [1]),
                (([],), []),
            ],
            "solution_code": (
                "def solution_1(values):\n"
                "    def insert(root, val):\n"
                "        if root is None:\n"
                "            return TreeNode(val)\n"
                "        if val < root.val:\n"
                "            root.left = insert(root.left, val)\n"
                "        else:\n"
                "            root.right = insert(root.right, val)\n"
                "        return root\n\n"
                "    def inorder(node, out):\n"
                "        if node:\n"
                "            inorder(node.left, out)\n"
                "            out.append(node.val)\n"
                "            inorder(node.right, out)\n\n"
                "    root = None\n"
                "    for v in values:\n"
                "        root = insert(root, v)\n"
                "    result = []\n"
                "    inorder(root, result)\n"
                "    return result\n"
            ),
        },
        {
            "title": "BST 최대 깊이 구하기",
            "fn_name": "solution_2",
            "statement_md": (
                "정수 리스트 `values`를 순서대로 BST에 삽입했을 때, 트리의 최대 깊이(루트를 깊이 1로 셈)를 "
                "반환하세요. 빈 리스트라면 `0`을 반환하세요.\n\n"
                "- 제한사항: 0 <= len(values) <= 10,000"
            ),
            "stub": (
                "def solution_2(values):\n"
                "    # TODO: BST를 만들고 재귀로 최대 깊이를 반환하세요.\n"
                "    pass\n"
            ),
            "cases": [
                (([8, 3, 10, 1, 6, 14, 4, 7, 13],), 4),
                (([5, 3, 8],), 2),
                (([1],), 1),
                (([],), 0),
            ],
            "solution_code": (
                "def solution_2(values):\n"
                "    def insert(root, val):\n"
                "        if root is None:\n"
                "            return TreeNode(val)\n"
                "        if val < root.val:\n"
                "            root.left = insert(root.left, val)\n"
                "        else:\n"
                "            root.right = insert(root.right, val)\n"
                "        return root\n\n"
                "    def depth(node):\n"
                "        if node is None:\n"
                "            return 0\n"
                "        return 1 + max(depth(node.left), depth(node.right))\n\n"
                "    root = None\n"
                "    for v in values:\n"
                "        root = insert(root, v)\n"
                "    return depth(root)\n"
            ),
        },
    ],
}
