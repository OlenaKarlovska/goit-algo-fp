''' Завдання 3. Дерева, алгоритм Дейкстри
Розробіть алгоритм Дейкстри для знаходження найкоротших шляхів у зваженому графі,
використовуючи бінарну купу. Завдання включає створення графа,
використання піраміди для оптимізації вибору вершин та обчислення найкоротших шляхів від початкової вершини до всіх інших.
'''

import heapq

class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, weight):
        """Додає ребро u -> v з вагою weight (для ненаправленого графа додаємо обидва напрямки)."""
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        self.graph[u].append((v, weight))
        self.graph[v].append((u, weight)) 

    def dijkstra(self, start):
        """Алгоритм Дейкстри з використанням бінарної купи (heapq)."""
        distances = {node: float('inf') for node in self.graph}
        distances[start] = 0
        visited = set()

        pq = [(0, start)]

        while pq:
            current_distance, current_node = heapq.heappop(pq)

            if current_node in visited:
                continue
            visited.add(current_node)

            for neighbor, weight in self.graph[current_node]:
                distance = current_distance + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(pq, (distance, neighbor))

        return distances

    def print_graph(self):
        print("Граф:")
        for node in self.graph:
            print(f"{node} -> {self.graph[node]}")

if __name__ == "__main__":
    g = Graph()

    g.add_edge('A', 'B', 4)
    g.add_edge('A', 'C', 2)
    g.add_edge('B', 'C', 5)
    g.add_edge('B', 'D', 10)
    g.add_edge('C', 'E', 3)
    g.add_edge('E', 'D', 4)
    g.add_edge('D', 'F', 11)

    g.print_graph()

    start_vertex = 'A'
    print(f"\nАлгоритм Дейкстри (початкова вершина: {start_vertex}):")
    distances = g.dijkstra(start_vertex)

    for vertex, dist in distances.items():
        print(f"Відстань від {start_vertex} до {vertex}: {dist}")

