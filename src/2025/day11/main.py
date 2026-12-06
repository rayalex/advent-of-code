import re as regex

from utils.io import read_lines_here
from utils.matrix import Matrix

lines = read_lines_here("input.txt", __file__)

# pre-process the lines to extract the nodes (as we need numeric indices for our matrix)
# would be good to parameterize matrix class to take non-numeric indices, but oh well
# that's a job for next year
nodes = sorted({match for line in lines for match in regex.findall(r"\w\w\w", line)})

node_to_index = {node: idx for idx, node in enumerate(nodes)}
index_to_node = {idx: node for idx, node in enumerate(nodes)}

# create adjacency matrix
n = len(nodes)
adj_matrix = Matrix.empty(n, n, 0)

for line in lines:
    parts = line.split(":")
    src_node = parts[0].strip()
    dest_nodes = [n.strip() for n in parts[1].split(" ") if n.strip()]

    src_idx = node_to_index[src_node]
    for dest_node in dest_nodes:
        dest_idx = node_to_index[dest_node]
        adj_matrix.set(src_idx, dest_idx, 1)


def get_topological_order() -> list[str]:
    n = adj_matrix.rows
    in_degree = [0] * n

    for col in range(n):
        for row in range(n):
            in_degree[col] += adj_matrix.get(row, col)

    order = []
    zero_in_degree = [i for i in range(n) if in_degree[i] == 0]

    while zero_in_degree:
        node = zero_in_degree.pop(0)
        order.append(index_to_node[node])

        for neighbor in range(n):
            if adj_matrix.get(node, neighbor) == 1:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    zero_in_degree.append(neighbor)

    if len(order) != n:
        raise ValueError("Graph has at least one cycle.")

    return order


topo_order = get_topological_order()


def total_paths(start: str, end: str) -> int:
    # count how many paths are between `you` and `out`
    start_idx = node_to_index[start]
    end_idx = node_to_index[end]

    path_counts = [0] * adj_matrix.rows
    path_counts[start_idx] = 1
    for node in topo_order:
        node_idx = node_to_index[node]
        for neighbor in range(adj_matrix.cols):
            if adj_matrix.get(node_idx, neighbor) == 1:
                path_counts[neighbor] += path_counts[node_idx]
    return path_counts[end_idx]


def part1():
    return total_paths("you", "out")


def part2():
    # oh god, why...
    # anyway, looks like we can leverage the fact that disjoint, connected paths multiply,
    # so we split into sub paths and sum them up, e.g.:
    #     o    o
    #    / \ / \ 9 in total (3 * 3)
    # o - o - o - o
    #    \ / \ /
    #     o   o
    return total_paths("svr", "dac") * total_paths("dac", "fft") * total_paths(
        "fft", "out"
    ) + total_paths("svr", "fft") * total_paths("fft", "dac") * total_paths("dac", "out")


print(nodes)
print(adj_matrix)
print("Part 1:", part1())
print("Part 2:", part2())
