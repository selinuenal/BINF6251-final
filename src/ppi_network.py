"""
BFS-based protein-protein interaction network analysis.

Functions for graph construction, breadth-first search,
connected component identification, and protein removal analysis.
"""

from collections import deque

def build_graph(edge_list, nodes=None):
    """
    Build an undirected graph from protein interaction pairs.

    Parameters:
        edge_list: Iterable of (protein1, protein2) pairs.
        nodes: Optional iterable of protein identifiers,
               including isolated proteins.

    Returns:
        Dictionary mapping each protein to a set of neighbors.
    """
    graph = {}

    # Initialize all provided proteins, including isolated proteins
    if nodes is not None:
        for protein in nodes:
            graph[protein] = set()

    for protein1, protein2 in edge_list:
        # Skip self-loops
        if protein1 == protein2:
            continue

        # Add proteins if they are not already in the graph
        if protein1 not in graph:
            graph[protein1] = set()

        if protein2 not in graph:
            graph[protein2] = set()

        # Add the interaction in both directions
        graph[protein1].add(protein2)
        graph[protein2].add(protein1)

    return graph


def bfs(graph, start):
    """
    Find all proteins reachable from a starting protein
    using Breadth-First Search (BFS).

    Parameters:
        graph: Dictionary mapping proteins to sets of neighbors.
        start: Starting protein identifier.

    Returns:
        Set of proteins reachable from start.
    """
    if start not in graph:
        return set()

    visited = {start}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visited


def find_components(graph):
    """
    Find all connected components in the graph using BFS.

    Parameters:
        graph: Dictionary mapping proteins to sets of neighbors.

    Returns:
        List of sets, where each set is a connected component.
    """
    visited = set()
    components = []

    for protein in graph:
        if protein not in visited:
            component = bfs(graph, protein)

            components.append(component)
            visited.update(component)

    return components


def remove_protein(graph, protein):
    """
    Remove a protein and its interactions without changing
    the original graph.

    Parameters:
        graph: Dictionary mapping proteins to sets of neighbors.
        protein: Identifier of the protein to remove.

    Returns:
        A new graph without the selected protein.
    """
    # Copy the graph and each neighbor set
    new_graph = {
        node: neighbors.copy()
        for node, neighbors in graph.items()
    }

    # Return unchanged copy if protein is not present
    if protein not in new_graph:
        return new_graph

    # Remove protein from its neighbors
    for neighbor in new_graph[protein]:
        new_graph[neighbor].remove(protein)

    # Remove the protein itself
    del new_graph[protein]

    return new_graph


def analyze_network(graph):
    """
    Analyze how removing each protein affects connectivity.

    Returns:
        Baseline component count, baseline largest component size,
        and a list of results for each protein removal.
    """
    baseline_components = find_components(graph)
    baseline_count = len(baseline_components)

    if baseline_count == 0:
        baseline_largest = 0
    else:
        baseline_largest = max(len(c) for c in baseline_components)

    results = []

    for protein in graph:
        modified_graph = remove_protein(graph, protein)
        components = find_components(modified_graph)

        component_count = len(components)

        if component_count == 0:
            largest_component = 0
        else:
            largest_component = max(len(c) for c in components)

        change_count = component_count - baseline_count
        change_largest = largest_component - baseline_largest

        results.append({
            "protein": protein,
            "component_count": component_count,
            "largest_component": largest_component,
            "change_count": change_count,
            "change_largest": change_largest
        })

    return baseline_count, baseline_largest, results