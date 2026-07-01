"""그래프/트리/배열 시각화 헬퍼. 모든 노트북에서 공용으로 import해서 쓴다."""
import matplotlib.pyplot as plt
import networkx as nx


def draw_graph(G, visited=None, current=None, path=None, title="", pos=None, ax=None):
    """networkx 그래프를 그리며 방문 노드/현재 노드/경로를 색으로 강조."""
    visited = visited or set()
    path = path or []
    if pos is None:
        pos = nx.spring_layout(G, seed=42)

    own_fig = ax is None
    if own_fig:
        fig, ax = plt.subplots(figsize=(5, 4))

    path_edges = set(zip(path, path[1:]))
    node_colors = []
    for n in G.nodes():
        if n == current:
            node_colors.append("#ff7f0e")
        elif n in path:
            node_colors.append("#2ca02c")
        elif n in visited:
            node_colors.append("#9ecae1")
        else:
            node_colors.append("#d9d9d9")

    edge_colors = []
    for e in G.edges():
        if e in path_edges or (e[1], e[0]) in path_edges:
            edge_colors.append("#2ca02c")
        else:
            edge_colors.append("#bbbbbb")

    nx.draw_networkx_edges(G, pos, ax=ax, edge_color=edge_colors, width=2)
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors, node_size=700, edgecolors="black")
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=11, font_weight="bold")
    if nx.get_edge_attributes(G, "weight"):
        nx.draw_networkx_edge_labels(G, pos, ax=ax, edge_labels=nx.get_edge_attributes(G, "weight"))
    ax.set_title(title)
    ax.axis("off")
    if own_fig:
        plt.show()
    return pos


def _tree_layout(root, x=0.0, y=0.0, dx=1.0, depth=0, coords=None):
    """이진트리 좌표를 재귀적으로 계산 (중위 순회 기반 x좌표 배치)."""
    if coords is None:
        coords = {}
    if root is None:
        return coords, x
    if getattr(root, "left", None) is not None:
        coords, x = _tree_layout(root.left, x, y, dx, depth + 1, coords)
    coords[root] = (x, -depth)
    my_x = x
    x += dx
    if getattr(root, "right", None) is not None:
        coords, x = _tree_layout(root.right, x, y, dx, depth + 1, coords)
    coords[root] = (my_x, -depth)
    return coords, x


def draw_tree(root, highlight=None, title="", ax=None):
    """이진트리(BST 포함)를 matplotlib으로 렌더링. highlight는 강조할 노드 값의 집합."""
    highlight = highlight or set()
    if root is None:
        return
    coords, _ = _tree_layout(root)

    own_fig = ax is None
    if own_fig:
        fig, ax = plt.subplots(figsize=(6, 4))

    for node, (x, y) in coords.items():
        if getattr(node, "left", None) is not None:
            lx, ly = coords[node.left]
            ax.plot([x, lx], [y, ly], color="#bbbbbb", zorder=1)
        if getattr(node, "right", None) is not None:
            rx, ry = coords[node.right]
            ax.plot([x, rx], [y, ry], color="#bbbbbb", zorder=1)

    for node, (x, y) in coords.items():
        color = "#ff7f0e" if node.val in highlight else "#9ecae1"
        ax.scatter([x], [y], s=900, color=color, edgecolors="black", zorder=2)
        ax.text(x, y, str(node.val), ha="center", va="center", fontweight="bold", zorder=3)

    ax.set_title(title)
    ax.axis("off")
    if own_fig:
        plt.show()


def draw_array(arr, pointers=None, highlight_range=None, title="", ax=None):
    """배열을 박스로 그리고 pointers({'i': 0, 'j': 3})와 하이라이트 구간을 표시."""
    pointers = pointers or {}
    own_fig = ax is None
    if own_fig:
        fig, ax = plt.subplots(figsize=(min(1.2 * len(arr) + 1, 12), 2.5))

    for idx, val in enumerate(arr):
        in_range = highlight_range is not None and highlight_range[0] <= idx <= highlight_range[1]
        face = "#ffe08a" if in_range else "#f0f0f0"
        ax.add_patch(plt.Rectangle((idx, 0), 1, 1, facecolor=face, edgecolor="black"))
        ax.text(idx + 0.5, 0.5, str(val), ha="center", va="center", fontsize=12)

    for name, idx in pointers.items():
        ax.annotate(name, xy=(idx + 0.5, 0), xytext=(idx + 0.5, -0.6),
                    ha="center", fontweight="bold", color="#d62728",
                    arrowprops=dict(arrowstyle="->", color="#d62728"))

    ax.set_xlim(0, len(arr))
    ax.set_ylim(-0.8, 1.2)
    ax.set_title(title)
    ax.axis("off")
    if own_fig:
        plt.show()


def play_steps(draw_fns, ncols=3, figsize_per=(3.2, 3)):
    """알고리즘의 각 스텝을 그리는 함수 목록을 한 번에 격자로 렌더링.

    draw_fns: 각 원소가 (ax) -> None 형태의 콜러블인 리스트. 스텝 순서대로 표시된다.
    """
    n = len(draw_fns)
    ncols = min(ncols, n) if n else 1
    nrows = (n + ncols - 1) // ncols
    fig, axes = plt.subplots(nrows, ncols, figsize=(figsize_per[0] * ncols, figsize_per[1] * nrows))
    axes = axes.flatten() if n > 1 else [axes]
    for i, fn in enumerate(draw_fns):
        fn(axes[i])
    for i in range(n, len(axes)):
        axes[i].axis("off")
    plt.tight_layout()
    plt.show()
