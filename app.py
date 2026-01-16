import heapq


def read_graph(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()

    # Read n and m
    n, m = map(int, lines[0].split())

    # Initialize adjacency matrix with infinity
    adj_matrix = [[float('inf')] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        adj_matrix[i][i] = 0

    edges = []
    for line in lines[1:]:
        if not line.strip(): continue
        u, v, w = map(int, line.split())
        adj_matrix[u][v] = w
        adj_matrix[v][u] = w
        edges.append((w, u, v))

    return n, adj_matrix, edges


def get_mst_weight(nodes, all_edges):
    """
    Calculates MST weight for a subset of nodes using Kruskal's logic.
    """
    if not nodes:
        return 0

    nodes_set = set(nodes)
    parent = {node: node for node in nodes}

    def find(i):
        if parent[i] == i:
            return i
        return find(parent[i])

    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i != root_j:
            parent[root_i] = root_j
            return True
        return False

    mst_weight = 0
    edges_count = 0

    # Filter edges that only connect nodes in our current subset
    for w, u, v in all_edges:
        if u in nodes_set and v in nodes_set:
            if union(u, v):
                mst_weight += w
                edges_count += 1
                if edges_count == len(nodes) - 1:
                    break

    # If the nodes aren't fully connected, return a high cost
    return mst_weight if (edges_count == len(nodes) - 1 or len(nodes) == 1) else float('inf')


def a_star_tsp(n, adj_matrix, sorted_edges):
    start_node = 1
    # Priority Queue stores: (f_score, current_node, path_tuple, current_g_score)
    # path_tuple contains visited nodes in order
    pq = []

    # Initial state
    initial_path = (start_node,)
    initial_g = 0
    unvisited = [i for i in range(1, n + 1) if i != start_node]
    h = get_mst_weight(unvisited + [start_node], sorted_edges)

    heapq.heappush(pq, (initial_g + h, start_node, initial_path, initial_g))

    while pq:
        f, u, path, g = heapq.heappop(pq)

        # Goal state: All nodes visited
        if len(path) == n:
            # Add cost to return to start
            return_cost = adj_matrix[u][start_node]
            if return_cost != float('inf'):
                total_weight = g + return_cost
                return path, total_weight
            continue

        # Explore neighbors
        visited_set = set(path)
        for v in range(1, n + 1):
            if v not in visited_set and adj_matrix[u][v] != float('inf'):
                new_g = g + adj_matrix[u][v]
                new_path = path + (v,)

                # Heuristic: MST of (unvisited nodes + start_node)
                unvisited = [i for i in range(1, n + 1) if i not in new_path]
                # hMST(n) per instructions: MST of S U {start}
                h = get_mst_weight(unvisited + [start_node], sorted_edges)

                heapq.heappush(pq, (new_g + h, v, new_path, new_g))

    return None, float('inf')


def main():
    try:
        n, adj_matrix, sorted_edges = read_graph('graph.txt')
        path, weight = a_star_tsp(n, adj_matrix, sorted_edges)

        if path:
            # Format output: i1 i2 ... in weight
            output = " ".join(map(str, path)) + f" {weight}"
            print(output)
        else:
            print("No Hamiltonian cycle found.")
    except FileNotFoundError:
        print("Error: graph.txt not found.")


if __name__ == "__main__":
    main()