# 자료구조 · 알고리즘 코딩테스트 완전정복

처음 코딩을 배우는 사람도 그림을 보며 따라올 수 있도록, **빅오부터 트라이/비트마스킹까지 20개 주제**를
개념 → 시각화 → 핵심 구현 → 카카오/프로그래머스 스타일 문제 → 자동 채점 → 모범 답안 순서로 정리한
Jupyter 노트북 시리즈입니다.

## 구성

```
coding-test/
├── requirements.txt      # numpy, matplotlib, networkx, jupyter, nbformat, nbclient
├── utils/
│   ├── viz.py             # draw_graph, draw_tree, draw_array, play_steps (matplotlib + networkx 시각화)
│   ├── checker.py         # check(func, cases) 자동 채점, recap_quiz(qa_list) 복습 퀴즈
│   └── structures.py      # Node, TreeNode, Graph, UnionFind 등 공용 자료구조
├── content/               # 주제별 콘텐츠 데이터 (00_index ~ 20_trie_bitmask)
├── build_notebooks.py     # content/ -> notebooks/*.ipynb 를 조립하는 생성 스크립트
└── notebooks/             # 실제로 열어서 학습하는 노트북 21개
```

## 노트북 목차

| # | 주제 |
|---|---|
| 00 | 인덱스 (커리큘럼 로드맵 + 통합 복습) |
| 01 | 시간복잡도와 빅오(Big-O) 표기법 |
| 02 | 배열 기초와 투 포인터(Two Pointer) |
| 03 | 스택(Stack)과 큐(Queue) |
| 04 | 연결리스트(Linked List) |
| 05 | 해시테이블(Hash Table) |
| 06 | 재귀(Recursion) |
| 07 | 정렬(Sorting) 6종 비교 |
| 08 | 이진 탐색(Binary Search) |
| 09 | 슬라이딩 윈도우(Sliding Window) |
| 10 | 트리(Tree)와 이진 탐색 트리(BST) |
| 11 | 힙(Heap)과 우선순위 큐(Priority Queue) |
| 12 | 그래프(Graph) 표현 방법 |
| 13 | BFS(너비 우선 탐색)와 DFS(깊이 우선 탐색) |
| 14 | 백트래킹(Backtracking) |
| 15 | 다이나믹 프로그래밍(DP) |
| 16 | 그리디(Greedy) 알고리즘 |
| 17 | 최단 경로 — 다익스트라, 벨만-포드 |
| 18 | 최소 신장 트리(MST) — 크루스칼, 프림 |
| 19 | Union-Find(분리집합) |
| 20 | 트라이(Trie)와 비트마스킹(Bitmasking) |

각 노트북은 아래 순서로 구성됩니다.

1. 🔄 지난 시간 복습 (직전 주제 핵심 개념 복습 퀴즈)
2. 📖 개념 설명 (정의, 시간/공간복잡도, 언제 쓰는지)
3. 🎨 그림으로 이해하기 (matplotlib + networkx 단계별 시각화)
4. 💻 핵심 구현 (알고리즘 레퍼런스 코드)
5. 📝 코딩테스트 문제 2개 (카카오/프로그래머스 스타일, 스텁 함수 제공)
6. ✅ 채점 (`check(solution, cases)`로 자동 채점)
7. 🗝️ 모범 답안

## 시작하기

```bash
pip install -r requirements.txt
jupyter notebook notebooks/00_index.ipynb
```

노트북을 새로 생성/재생성하려면:

```bash
python build_notebooks.py
```
