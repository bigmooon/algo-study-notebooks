"""content/ 안의 주제별 모듈을 읽어 notebooks/*.ipynb 를 조립해서 생성한다.

사용법: python build_notebooks.py
"""
import importlib
import os

from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
import nbformat as nbf

HERE = os.path.dirname(os.path.abspath(__file__))
NOTEBOOKS_DIR = os.path.join(HERE, "notebooks")

TOPIC_MODULES = [
    "topic01_bigO",
    "topic02_array_two_pointer",
    "topic03_stack_queue",
    "topic04_linked_list",
    "topic05_hash_table",
    "topic06_recursion",
    "topic07_sorting",
    "topic08_binary_search",
    "topic09_sliding_window",
    "topic10_tree_bst",
    "topic11_heap_priority_queue",
    "topic12_graph_representation",
    "topic13_bfs_dfs",
    "topic14_backtracking",
    "topic15_dynamic_programming",
    "topic16_greedy",
    "topic17_shortest_path",
    "topic18_mst",
    "topic19_union_find",
    "topic20_trie_bitmask",
]

SETUP_CODE = """import sys, os
sys.path.insert(0, os.path.abspath('..'))
%matplotlib inline
import matplotlib.pyplot as plt
from utils.viz import draw_graph, draw_tree, draw_array, play_steps
from utils.checker import check, recap_quiz
from utils.structures import (
    Node, TreeNode, Graph, UnionFind,
    build_linked_list, linked_list_to_list, build_bst,
)
"""


def build_topic_notebook(topic, prev_topic):
    cells = [new_markdown_cell(f"# {topic['title']}\n\n{topic['goal_md']}")]
    cells.append(new_code_cell(SETUP_CODE))

    if prev_topic is not None and topic.get("recap_qa"):
        cells.append(new_markdown_cell(f"## 🔄 지난 시간 복습: {prev_topic['title']}\n\n엔터만 치면 정답을 바로 보여줍니다."))
        cells.append(new_code_cell(f"recap_quiz({topic['recap_qa']!r})"))

    cells.append(new_markdown_cell("## 📖 개념\n\n" + topic["concept_md"]))

    if topic.get("viz_code"):
        cells.append(new_markdown_cell("## 🎨 그림으로 이해하기"))
        cells.append(new_code_cell(topic["viz_code"]))

    if topic.get("core_impl_code"):
        cells.append(new_markdown_cell("## 💻 핵심 구현"))
        cells.append(new_code_cell(topic["core_impl_code"]))

    cells.append(new_markdown_cell("## 📝 코딩테스트 문제\n\n카카오/프로그래머스 스타일 문제입니다. 스텁 함수를 채운 뒤 채점 셀을 실행하세요."))
    for i, p in enumerate(topic["problems"], 1):
        cells.append(new_markdown_cell(f"### 문제 {i}. {p['title']}\n\n{p['statement_md']}"))
        cells.append(new_code_cell(p["stub"]))
        cells.append(new_markdown_cell("**✅ 채점** — 아래 셀을 실행해서 자동 채점하세요."))
        cells.append(new_code_cell(f"check({p['fn_name']}, {p['cases']!r})"))
        cells.append(new_markdown_cell("**🗝️ 모범 답안**"))
        cells.append(new_code_cell(p["solution_code"] + f"\ncheck({p['fn_name']}, {p['cases']!r})"))

    nb = new_notebook(cells=cells)
    nb.metadata["language_info"] = {"name": "python", "pygments_lexer": "ipython3"}
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    return nb


def build_index_notebook(index_content, topics):
    cells = [new_markdown_cell(index_content["intro_md"])]
    cells.append(new_code_cell(SETUP_CODE))

    cells.append(new_markdown_cell("## 🗺️ 커리큘럼 로드맵"))
    cells.append(new_code_cell(index_content["roadmap_code"]))

    links_md = "## 📚 주제 목록\n\n" + "\n".join(
        f"{i:02d}. [{t['title']}]({t['id']}.ipynb)" for i, t in enumerate(topics, 1)
    )
    cells.append(new_markdown_cell(links_md))

    cells.append(new_markdown_cell("## 🔁 전체 복습 퀴즈\n\n20개 주제에서 뽑은 핵심 문제입니다. 막히면 각 주제 노트북으로 돌아가 복습하세요."))
    cells.append(new_code_cell(f"recap_quiz({index_content['final_quiz']!r})"))

    nb = new_notebook(cells=cells)
    nb.metadata["language_info"] = {"name": "python", "pygments_lexer": "ipython3"}
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    return nb


def main():
    os.makedirs(NOTEBOOKS_DIR, exist_ok=True)
    topics = [importlib.import_module(f"content.{m}").TOPIC for m in TOPIC_MODULES]

    for i, topic in enumerate(topics):
        prev_topic = topics[i - 1] if i > 0 else None
        nb = build_topic_notebook(topic, prev_topic)
        path = os.path.join(NOTEBOOKS_DIR, f"{topic['id']}.ipynb")
        nbf.write(nb, path)
        print(f"generated {path}")

    index_content = importlib.import_module("content.topic00_index").INDEX
    nb = build_index_notebook(index_content, topics)
    path = os.path.join(NOTEBOOKS_DIR, "00_index.ipynb")
    nbf.write(nb, path)
    print(f"generated {path}")


if __name__ == "__main__":
    main()
