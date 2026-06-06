import numpy as np

class Graph:
    """
    Хранит ориентированный граф в виде списка дуг и числа вершин.
    Умеет показывать исходящие дуги и переводить в другие представления.
    """

    def __init__(self, data, repr_name, num_vertices=None):
        """
        data - граф в одном из представлений (матрица, список и т.д.)
        repr_name - строка с названием представления:
            'adjacency_matrix', 'incidence_matrix', 'adjacency_list',
            'edge_list', 'sorted_edge_list'
        num_vertices - число вершин (только если не очевидно, например для edge_list)
        """
        # Превращаем любое представление в список дуг и количество вершин
        if repr_name == 'adjacency_matrix':
            self.n = data.shape[0]  # матрица квадратная
            self.edges = []
            for i in range(self.n):
                for j in range(self.n):
                    if data[i, j] == 1:
                        self.edges.append((i, j))

        elif repr_name == 'incidence_matrix':
            self.n = data.shape[0]
            self.edges = []
            for k in range(data.shape[1]):
                col = data[:, k]
                starts = np.where(col == 1)[0]
                ends = np.where(col == -1)[0]
                self.edges.append((starts[0], ends[0]))

        elif repr_name == 'adjacency_list':
            self.n = len(data)
            self.edges = []
            for i, neighbors in enumerate(data):
                for j in neighbors:
                    self.edges.append((i, j))

        elif repr_name == 'edge_list' or repr_name == 'sorted_edge_list':
            self.edges = list(data)
            if num_vertices is not None:
                self.n = num_vertices
            else:
                all_v = set()
                for u, v in self.edges:
                    all_v.add(u); all_v.add(v)
                self.n = max(all_v) + 1 if all_v else 0

        else:
            raise ValueError(f"Неизвестный формат: {repr_name}")

        self.repr = repr_name 

    # Задание 3: исходящие дуги из вершины
    def get_outgoing(self, vertex): 
        """Возвращает список дуг (i, j), выходящих из вершины vertex."""
        result = []
        for i, j in self.edges:
            if i == vertex:
                result.append((i, j))
        return result

    def get_outgoing_edges(self, vertex):
        return self.get_outgoing(vertex)

    # Задание 4: перевод в другое представление
    def convert_to(self, to_repr):
        """
        Возвращает граф в новом представлении to_repr.
        sorted_edge_list не принимаем (по условию).
        """
        if to_repr == 'sorted_edge_list':
            raise ValueError("Упорядоченный список дуг не поддерживается в задании 4")

        if to_repr == 'adjacency_matrix':
            A = np.zeros((self.n, self.n), dtype=int)
            for i, j in self.edges:
                if 0 <= i < self.n and 0 <= j < self.n:
                    A[i, j] = 1
            return A

        elif to_repr == 'incidence_matrix':
            e = len(self.edges)
            I = np.zeros((self.n, e), dtype=int)
            for k, (i, j) in enumerate(self.edges):
                I[i, k] = 1
                I[j, k] = -1
            return I

        elif to_repr == 'adjacency_list':
            L = [[] for _ in range(self.n)]
            for i, j in self.edges:
                L[i].append(j)
            return L

        elif to_repr == 'edge_list':
            return list(self.edges)

        else:
            raise ValueError(f"Неизвестное представление: {to_repr}")

