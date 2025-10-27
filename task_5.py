''' Завдання 5. Візуалізація обходу бінарного дерева
Використовуючи код із завдання 4 для побудови бінарного дерева, необхідно створити програму на Python, яка візуалізує обходи дерева: у глибину та в ширину.
Вона повинна відображати кожен крок у вузлах з різними кольорами, використовуючи 16-систему RGB (приклад #1296F0). 
Кольори вузлів мають змінюватися від темних до світлих відтінків, залежно від послідовності обходу.
Кожен вузол при його відвідуванні має отримувати унікальний колір, який візуально відображає порядок обходу.
 👉🏻 Примітка. Використовуйте стек та чергу, НЕ рекурсію'''

import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

#   Клас вузла дерева
class Node:
    def __init__(self, key, color="#1E3A8A"):  # темно-синій стартовий колір
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

#   Побудова графа
def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

#   Візуалізація дерева
def draw_tree(tree_root, title="Binary Tree"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title, fontsize=14)
    nx.draw(tree, pos=pos, labels=labels, arrows=False,
            node_size=2500, node_color=colors, font_size=10)
    plt.show()

#   Генератор кольорів
def generate_gradient_colors(n):
    """Генерує n кольорів від темно-синього до світло-блакитного."""
    colors = []
    for i in range(n):
        intensity = int(50 + (205 * (i / (n - 1)))) if n > 1 else 255
        colors.append(f"#{intensity:02X}{int(150 + i * 50 / n):02X}F0")
    return colors

#   Обхід у глибину (DFS)
def dfs_traversal(root):
    if not root:
        return
    stack = [root]
    visited = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.append(node)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
    return visited

#   Обхід у ширину (BFS)
def bfs_traversal(root):
    if not root:
        return
    queue = deque([root])
    visited = []

    while queue:
        node = queue.popleft()
        visited.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return visited

#   Візуалізація кроків обходу
def visualize_traversal(root, traversal_func, title):
    order = traversal_func(root)
    colors = generate_gradient_colors(len(order))
    for i, node in enumerate(order):
        node.color = colors[i]
        draw_tree(root, f"{title} — крок {i+1}: відвідуємо {node.val}")

#   Демонстрація
if __name__ == "__main__":
    # Побудова дерева вручну
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(6)
    root.right.right = Node(7)

    print("Початкове дерево")
    draw_tree(root, "Початкове бінарне дерево")

    print("Обхід у глибину (DFS)")
    visualize_traversal(root, dfs_traversal, "Обхід у глибину (DFS)")

    for node in bfs_traversal(root):
        node.color = "#1E3A8A"

    print("Обхід у ширину (BFS)")
    visualize_traversal(root, bfs_traversal, "Обхід у ширину (BFS)")
