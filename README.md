# Human DNA Repair PPI Network Analysis Using Breadth-First Search (BFS)

**Author:** Selin Uenal

**Course:** BINF6251 – Algorithms for Bioinformatics Lab

## Project Overview

### Research Question

How does the removal of individual DNA repair proteins affect the connectivity of a human protein-protein interaction (PPI) network?

### Background

DNA repair involves interactions between numerous proteins that work together to maintain genomic stability. Representing these protein interactions as a graph allows us to investigate the structural importance of individual proteins and how their removal affects network connectivity.

### Algorithm

This project uses Breadth-First Search (BFS), a graph traversal algorithm, to identify connected components in an undirected, unweighted protein-protein interaction network. Each protein is independently removed from the original network, and BFS is used to evaluate changes in network connectivity.

### Inputs and Outputs

The biological dataset was generated using Reactome and STRING and consists of 344 human DNA repair proteins and 4,146 high-confidence physical protein associations.

The main outputs of this analysis include:

- Baseline number of connected components and size of the largest connected component.
- Changes in network connectivity following individual protein removal.
- Identification of articulation points.
- Identification of proteins that become disconnected following articulation point removal.
- Comparison of node degree and connectivity impact.
- Results tables and visualizations.

## Repository Structure

```text
BINF6251-final/
├── data/
│   ├── test_network.csv
│   ├── dna_repair_proteins.txt
│   ├── string_protein_mapping.tsv
│   ├── string_interactions.tsv
│   ├── string_node_degrees.tsv
│   ├── dna_repair_network.csv
│   └── dna_repair_nodes.csv
├── src/
│   ├── ppi_network.py
│   ├── ppi_network_prototype.ipynb
│   ├── data_preprocessing.ipynb
│   └── ppi_network_analysis.ipynb
├── tests/
│   └── test_ppi_network.ipynb
├── results/
│   ├── protein_removal_results.csv
│   ├── protein_removal_outcomes.png
│   ├── articulation_point_degrees.png
│   └── degree_vs_connectivity.png
├── PROPOSAL.md
├── CONCEPT.md
├── IMPLEMENTATION.md
├── FINAL_REFLECTION.md
├── requirements.txt
├── README.md
└── LICENSE
```

| File or Directory | Description |
|---|---|
| `data/` | Original exported datasets, processed biological datasets, and prototype test data. |
| `src/ppi_network.py` | Final implementation of the BFS-based network analysis functions. |
| `src/ppi_network_prototype.ipynb` | Original Part 3 prototype, preserved unchanged to document the initial implementation. |
| `src/data_preprocessing.ipynb` | Reactome and STRING data collection, preprocessing, and validation. |
| `src/ppi_network_analysis.ipynb` | Final biological network analysis and visualization. |
| `tests/test_ppi_network.ipynb` | Automated tests, NetworkX validation, and runtime evaluation. |
| `results/` | Protein removal results and generated figures. |
| `PROPOSAL.md` | Part 1: Initial research question, algorithm selection, and project proposal. |
| `CONCEPT.md` | Part 2: Conceptual design, pseudocode, complexity analysis, and validation plan. |
| `IMPLEMENTATION.md` | Part 3: Implementation progress report, prototype demonstration, and initial observations. |
| `FINAL_REFLECTION.md` | Part 4: Final project reflection. |
| `requirements.txt` | Python package dependencies. |
| `README.md` | Project documentation, installation instructions, Quick Start, usage, and results. |

## Installation and Setup

This project was developed and tested using Python 3.14.6 on macOS.

### Dependencies

- Jupyter: Running the analysis and testing notebooks.
- Matplotlib: Generating results visualizations.
- NetworkX: Independent validation of the BFS implementation.

All required packages are listed in `requirements.txt`.

### Environment Setup

1. Clone the repository and navigate to the project directory:

   ```bash
   git clone https://github.com/selinuenal/BINF6251-final.git
   cd BINF6251-final
   ```

2. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

3. Activate the virtual environment:

   ```bash
   source .venv/bin/activate
   ```

4. Install the required dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

### Running the Notebooks

The notebooks can be run an IDE that supports Jupyter notebooks or Jupyter Notebook directly.

If using an IDE:

1. Ensure that the Python and Jupyter extensions are installed.
2. Open the `BINF6251-final` directory in VS Code.
3. Open the desired notebook.
4. Select the kernel in the upper-right corner of the notebook.
5. Select the Python interpreter associated with the `.venv` environment created during setup.
6. Run all cells in order.

## Quick Start

The processed biological dataset is included in the repository, so no additional data downloads or preprocessing are required to reproduce the analysis.

### Run the Biological Network Analysis

1. Complete the installation and environment setup described above.
2. Open `src/ppi_network_analysis.ipynb`.
3. Restart the kernel and run all cells in order.

### Required Inputs

| File | Description |
|---|---|
| `data/dna_repair_network.csv` | Edge list containing 4,146 protein interactions. |
| `data/dna_repair_nodes.csv` | List of 344 protein identifiers and their preferred names, including isolated proteins. |

### Expected Output

The baseline network analysis should produce the following results:

```text
Number of graph nodes: 344
Number of graph edges: 4146
Number of isolated proteins: 10
Baseline number of connected components: 13
Baseline largest component size: 330
```

The individual protein removal analysis should identify:

```text
Number of protein removals evaluated: 344
Proteins whose removal increases component count: 10
Proteins whose removal does not change component count: 324
Proteins whose removal decreases component count: 10
```

The following output files are generated in the `results/` directory:

- `protein_removal_results.csv`
- `protein_removal_outcomes.png`
- `articulation_point_degrees.png`
- `degree_vs_connectivity.png`

### Running the Prototype 

For a smaller demonstration of the original implementation, open `src/ppi_network_prototype.ipynb` and run all cells. This notebook uses a hand-crafted network of five proteins and four interactions from `data/test_network.csv`.

### Running the Tests 

Open `tests/test_ppi_network.ipynb` and run all cells to reproduce the automated tests, NetworkX comparisons, and runtime evaluation. All 14 tests should pass. Runtime measurements may vary depending on the hardware and execution environment.

## Usage and Options

### Algorithm Functions

The core algorithm is implemented in `src/ppi_network.py`. The functions can be imported into other Python scripts or Jupyter notebooks for use with different protein-protein interaction networks.

| Function | Parameters | Returns | Description |
|---|---|---|---|
| `build_graph()` | `edge_list`, `nodes=None` | Dictionary of neighbor sets | Constructs an undirected graph from interaction pairs. The optional `nodes` parameter allows isolated proteins to be included. |
| `bfs()` | `graph`, `start` | Set of reachable proteins | Performs breadth-first search from a specified starting protein. |
| `find_components()` | `graph` | List of sets | Identifies all connected components using BFS. |
| `remove_protein()` | `graph`, `protein` | Modified graph | Removes a protein and its associated interactions without modifying the original graph. |
| `analyze_network()` | `graph` | Baseline component count, baseline largest component size, and list of removal results | Evaluates changes in network connectivity following the independent removal of each protein. |

### Using a Custom Dataset

The algorithm is not specific to DNA repair proteins and can be applied to other undirected PPI networks.

Custom interaction datasets should be formatted as a CSV file with two columns, `protein1` and `protein2`, representing interacting protein pairs.

Example:

```csv
protein1,protein2
A,B
B,C
B,D
D,E
```

An optional node list can be provided to include proteins that do not appear in the interaction edge list.

The following example demonstrates how to use the algorithm from a notebook or Python script located in `src/`:

```python
from ppi_network import build_graph, analyze_network

edges = [("A", "B"), ("B", "C"), ("B", "D"), ("D", "E")]
nodes = ["A", "B", "C", "D", "E"]

graph = build_graph(edges, nodes=nodes)

baseline_count, baseline_largest, results = analyze_network(graph)

print(baseline_count)
print(baseline_largest)

for result in results:
    print(result)
```

### Output Fields

The individual protein removal analysis reports the following metrics:

| Field | Description |
|---|---|
| `protein` | Identifier of the removed protein. |
| `component_count` | Number of connected components after removal. |
| `largest_component` | Size of the largest connected component after removal. |
| `change_count` | Difference between the post-removal and baseline component counts. |
| `change_largest` | Difference between the post-removal and baseline largest component sizes. |

The biological analysis notebook additionally includes `protein_name` and `degree` in the exported results to support interpretation.

A positive `change_count` identifies an articulation point, while a negative `change_largest` indicates a reduction in the size of the largest connected component.

## Data Sources and Preprocessing

### Reactome

Human DNA repair proteins were identified using the UniProt-to-pathway mapping file (`UniProt2Reactome_All_Levels.txt`) obtained from [Reactome](https://reactome.org/download-data). The all-levels mapping file was selected to include proteins associated with the DNA Repair pathway and its subpathways.

The dataset was filtered for:

- Pathway: DNA Repair (R-HSA-73894)
- Species: Homo sapiens

After removing duplicate identifiers, 348 unique UniProt identifiers were obtained.

### STRING

The UniProt identifiers were submitted to [STRING](https://string-db.org/) to generate a protein-protein interaction network using the following settings:

| Parameter | Setting |
|---|---|
| Organism | Homo sapiens |
| Network type | Physical subnetwork |
| Minimum interaction confidence | High confidence (0.700) |
| Additional interactors | None |
| Disconnected nodes | Retained |
| Clustering | Disabled |

Of the 348 UniProt identifiers, 344 successfully mapped to unique STRING protein identifiers (98.85%). The four unmapped identifiers (O15527-4, P13051-1, Q9UIF7-3, and Q9UIF7-6) were excluded from further analysis.

### Preprocessing

STRING protein identifiers were selected as graph node identifiers, while preferred protein names were retained for interpretation and visualization.

The exported interaction data were checked for interactions below the confidence threshold, duplicate interactions, and self-loops. No additional interactions needed to be removed. The calculated node degrees were also checked against the original STRING node degree file.

A separate node list was generated to retain isolated proteins that would otherwise be excluded during graph construction from an edge list alone.

### Final Dataset

| Metric | Value |
|---|---:|
| Original UniProt identifiers | 348 |
| Successfully mapped identifiers | 344 |
| Unmapped identifiers | 4 |
| Total network proteins | 344 |
| Unique interactions | 4,146 |
| Isolated proteins | 10 |
| Average node degree | 24.1 |

### Data Reproducibility

The original STRING exports, filtered UniProt identifiers, and processed datasets are included in the `data/` directory.

The full Reactome mapping file (113 MB) is not included in the repository due to its size. Instructions for downloading this file and reproducing the data preparation workflow are provided in `src/data_preprocessing.ipynb`.

Running the preprocessing notebook is optional, as all processed data required for the final network analysis are included in the repository.

## Results and Biological Interpretation

### Baseline Network Connectivity

| Metric | Result |
|---|---:|
| Total proteins | 344 |
| Total interactions | 4,146 |
| Connected components | 13 |
| Largest connected component | 330 |
| Percentage of proteins in largest component | 95.93% |
| Two-protein components | 2 |
| Isolated proteins | 10 |

The majority of proteins belong to a single connected component, indicating that the DNA repair network is highly interconnected despite the presence of smaller disconnected components.

### Impact of Individual Protein Removal

All 344 proteins were independently removed from the original network to evaluate their impact on connectivity.

| Change in Component Count | Number of Proteins | Percentage |
|---|---:|---:|
| Increased | 10 | 2.91% |
| Unchanged | 324 | 94.19% |
| Decreased | 10 | 2.91% |

![Impact of Individual Protein Removal](results/protein_removal_outcomes.png)

Removal of 10 proteins increased the number of connected components, identifying them as articulation points. Removal of the 10 isolated proteins decreased the component count by one, while removal of the remaining 324 proteins did not change the component count.

These results suggest that the network is relatively robust to fragmentation following individual protein removal.

### Articulation Points

The following 10 proteins were identified as articulation points. Removal of each protein increased the number of connected components from 13 to 14 and reduced the size of the largest connected component from 330 to 328.

| Articulation Point | Node Degree | Disconnected Protein |
|---|---:|---|
| ERCC1 | 22 | USP45 |
| MLH1 | 18 | MBD4 |
| SLX4 | 26 | RTEL1 |
| RUVBL1 | 44 | PPP5C |
| PCNA | 73 | PARG |
| FIGNL1 | 3 | C1orf112 |
| TCEA1 | 44 | ELL |
| H2AX | 72 | EYA1 |
| H2BC3 | 74 | PHF6 |
| ERCC5 | 30 | NTHL1 |

All 10 articulation points had the same impact on the connectivity metrics. In each case, removal of the articulation point resulted in one additional protein becoming isolated from the largest connected component.

![Node Degree of Articulation Points](results/articulation_point_degrees.png)

### Node Degree and Connectivity Impact

One interesting finding was that proteins with higher node degrees did not necessarily have a greater impact on network connectivity.

For example, FIGNL1, which has only three interactions, had the same impact on connectivity as H2BC3, which has 74 interactions. Additionally, only three of the ten proteins with the highest node degrees were articulation points: H2BC3, PCNA, and H2AX.

Highly connected proteins such as BRCA1 and TP53 could be removed without increasing the number of connected components.

![Node Degree vs. Connectivity Impact](results/degree_vs_connectivity.png)

These results demonstrate that node degree alone is not sufficient to determine a protein's structural importance within a network. The arrangement of interactions and the availability of alternative paths also influence network connectivity.

### Biological Interpretation

The BFS-based analysis identified a subset of DNA repair proteins that are important for maintaining the structural connectivity of the selected PPI network. However, structural importance within a network should not be equated with biological essentiality.

For example, although removal of BRCA1 did not fragment the network, this does not indicate that BRCA1 is dispensable for DNA repair. The algorithm evaluates network topology rather than the functional consequences of protein loss.

The complete results for all 344 protein removals are available in `results/protein_removal_results.csv`.

## Testing and Validation

The correctness of the final implementation was evaluated using 14 tests in `tests/test_ppi_network.ipynb`.

### Prototype Tests and Edge Cases

The seven original tests developed during Part 3 were retained to verify that the final implementation maintains its original functionality. Four additional tests were introduced during Part 4.

| Test | Description | Result |
|---|---|---|
| 1 | Graph construction with duplicate interactions and self-loops | Passed |
| 2 | BFS on a disconnected graph | Passed |
| 3 | Connected component identification | Passed |
| 4 | Protein removal and preservation of the original graph | Passed |
| 5 | Empty graph | Passed |
| 6 | Full network analysis | Passed |
| 7 | Isolated protein | Passed |
| 8 | Graph construction with isolated proteins | Passed |
| 9 | Cyclic graph | Passed |
| 10 | Nonexistent protein | Passed |
| 11 | Single-protein network | Passed |

### Biological Network Validation

NetworkX was used as an independent baseline to evaluate the correctness of the BFS-based implementation on the human DNA repair dataset.

| Test | Description | Result |
|---|---|---|
| 12 | Baseline network connectivity and exact connected component membership | Passed |
| 13 | Comparison of connectivity metrics following all 344 individual protein removals | Passed |
| 14 | Identification of articulation points | Passed |

All 344 protein removal results matched the results obtained using NetworkX. Additionally, both implementations identified the same 10 articulation points.

All 14 tests passed, providing evidence of correctness on both small networks with known expected results and a larger biological dataset.

## Limitations and Assumptions

### Assumptions:

- Protein interactions are represented as an undirected graph.
- All qualifying interactions are treated equally, regardless of their STRING confidence scores.
- Self-loops and duplicate interactions are excluded.
- Isolated proteins are retained in the network.
- Each protein is removed independently from the original network rather than cumulatively.
- Network connectivity is evaluated using the number of connected components and the size of the largest connected component.

### Limitations:

- **Data completeness:** The network is limited to proteins identified through Reactome and successfully mapped to STRING. Missing or undocumented interactions may influence the results.
- **Confidence threshold:** The selected STRING confidence threshold of 0.700 affects which interactions are included. Different thresholds may produce different connectivity results and articulation points.
- **Unweighted interactions:** Differences in interaction confidence, strength, and biological significance are not considered.
- **Biological interpretation:** Network connectivity does not directly reflect protein essentiality or the functional consequences of protein loss.
- **Single-protein removal:** The analysis does not evaluate the combined effects of removing multiple proteins.
- **Connectivity metrics:** Changes in connected component count and largest component size may not capture more subtle changes in network structure, such as increased path lengths or reduced redundancy.
- **Scalability:** Although the implementation performed efficiently on the selected dataset, the O(V(V + E)) time complexity may become limiting for substantially larger networks.

## References

- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). *Introduction to Algorithms* (3rd ed.). MIT Press.
- [Reactome Pathway Database](https://reactome.org/)
- [Reactome DNA Repair Pathway (R-HSA-73894)](https://reactome.org/content/detail/R-HSA-73894)
- [Reactome Data Downloads](https://reactome.org/download-data)
- [STRING Protein-Protein Interaction Database](https://string-db.org/)
- [NetworkX Documentation](https://networkx.org/documentation/stable/)
- BINF6250/BINF6251 Course