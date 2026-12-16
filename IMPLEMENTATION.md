# Implementation Progress Report

## Project Snapshot
This project investigates how removing individual proteins from a human DNA-repair protein-protein interaction (PPI) network affects its connectivity. I am using Breadth-First Search (BFS) to identify connected components before and after removing each protein.

The initial implementation of all five functions is complete and has been tested using a small hand-crafted protein network. All seven automated tests passed, and validation with real PPI data is planned to be implmented next.

## What Is Implemented
All five functions outlined in the Part 2 pseudocode have been implemented in `src/ppi_network.ipynb`.

| Function | Implementation Status | Description |
|---|---|---|
| `build_graph(edge_list)` | Complete | Converts protein interaction pairs into an undirected adjacency list using a dictionary of sets. |
| `bfs(graph, start)` | Complete | Uses BFS to identify all proteins reachable from a starting protein. |
| `find_components(graph)` | Complete | Identifies connected components by running BFS on unvisited proteins. |
| `remove_protein(graph, protein)` | Complete | Removes a protein and its interactions from a copy of the graph without modifying the original. |
| `analyze_network(graph)` | Complete | Calculates baseline connectivity and records changes after removing each protein individually. |

This implementation pretty closely followed my initial plan from the Part 2 pseudocode. One minor change was using `collections.deque` for the BFS queue, which makes it faster to remove items from the front of the queue.

## Prototype Demo Description
To run the prototype, open `src/PPI_Network_Analysis.ipynb` in Jupyter Notebook or VS Code and run the cells in order.

The prototype uses a hand-crafted network stored in `data/test_network.csv`, containing five proteins and four interactions. The notebook reads this CSV file and converts the interactions into an adjacency list before running the BFS analysis.

The example network contains five proteins (A, B, C, D, and E) and four interactions:
```
A — B — C
    |
    D — E
```
The notebook displays the adjacency list, BFS traversal results, connected components, and connectivity measurements before and after removing individual proteins.

The original network contains one connected component with five proteins. Removing protein B divides the network into three components, with the largest containing two proteins. Removing protein D produces two components, while removing A, C, or E leaves the remaining network connected.

These results match the expected behavior described in the Part 2 validation plan.

## Data Documentation
The prototype uses a small hand-crafted dataset stored in `data/test_network.csv`. The dataset contains five proteins (A–E) and four interactions, represented as an edge list with two columns: `protein1` and `protein2`.

The CSV file is read into Python, and the `build_graph()` function converts the interactions into an undirected adjacency list.

Since the network was created manually, the expected results are known. The original network has one connected component containing five proteins. Removing protein B should produce three components, with the largest containing two proteins. These expected results are used to check whether the algorithm is working correctly.

## Initial Observations
The prototype worked as expected with the hand-crafted network. BFS correctly identified the connected proteins, and the connected-component function identified separate groups of proteins. The protein removal function also worked as expected, removing each protein and its interactions without changing the original graph. The full analysis showed that removing protein B had the greatest effect on connectivity, splitting the network into three components.

All seven automated tests passed, including tests for duplicate interactions, self-loops, disconnected graphs, isolated proteins, and empty graphs. The results matched the expected outcomes from the hand-crafted example, and no unexpected behavior was observed during initial testing.

## Reflection on Changes and Challenges
The implementation closely followed the pseudocode from Part 2, with only a few minor changes. The BFS function uses collections.deque to manage the queue more efficiently, and the implementation was organized into a Jupyter Notebook to make it easier to run and test the functions.

One challenge was getting the notebook to correctly load the CSV file from the data/ directory. The file path needed to be adjusted because the notebook is located in the src/ directory.

The hand-crafted network was used as originally planned to test the functions against known results. Keeping the prototype focused on this small network made it easier to verify the implementation and identify potential errors.

## Next Steps
The next step is to test the algorithm using real human DNA-repair protein interaction data from Reactome and BioGRID. The results will be compared with NetworkX to verify the accuracy of the implementation.

Additional testing will focus on evaluating runtime and how the algorithm performs with larger networks. The results will also be organized into a summary table to better compare the effects of individual protein removals. The program will continue to be refined and tested, with improvements made as needed based on the results.
 
## Generative AI Disclosure
I used Claude Opus 5.5 to assist with the following parts of this project:
1. **Testing and validation:** I used Claude to help brainstorm test cases for my functions, including edge cases, and help write assertions to check the expected results.
2. **Debugging:** I used Claude to troubleshoot issues with loading a CSV file into the notebook and correcting the file path.
3. **Documentation:** I used Claude to help organize and format parts of my implementation report and improve the clarity of my explanations, including the formating of my table and adding detail to docstrings.
