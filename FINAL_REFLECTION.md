# Final Reflection

## What Went Right

One of the biggest successes of this project was how smoothly I was able to transition from my original conceptual design to a working implementation. Breaking the algorithm down into five individual functions during Part 2 made the implementation process much more manageable. The pseudocode provided a clear starting point, and most of the original algorithm design remained unchanged throughout the project.

I also found the milestone structure particularly helpful. Developing a small prototype before working with a biological dataset allowed me to focus on understanding and validating the algorithm without having to worry about data collection and preprocessing at the same time.

Another major success was the validation process. I was able to reuse all seven of my original tests from Part 3, develop additional tests for edge cases, and independently validate my implementation against NetworkX. Seeing that all 344 protein removal results and all 10 articulation points matched NetworkX was especially rewarding.

From a personal learning perspective, I am proud that I was able to take an algorithm we learned in class and apply it to a biological question of my own choosing. It was exciting to go beyond implementing an algorithm for an assignment and actually use it to generate and interpret biological results.

## What Was Hard

One of the more challenging aspects of the final implementation was obtaining and preparing the biological dataset. While my original design focused primarily on the algorithm, I had to make several additional decisions regarding protein identifier mapping, interaction confidence thresholds, and which types of protein associations to include.

An important issue I encountered was that my original graph construction function only included proteins that appeared in the interaction edge list. This worked well for my prototype but would have excluded the ten isolated proteins present in the biological dataset. I addressed this by introducing an optional node list parameter to `build_graph()`, allowing isolated proteins to be retained without changing the behavior of the original implementation.

I also spent time reorganizing my repository during the final milestone. My prototype initially contained the algorithm implementation, demonstration, and tests in a single notebook. For the final release, I separated the algorithm into a reusable Python module and created dedicated notebooks for preprocessing, analysis, and testing. If I were to start over, I would establish this modular structure earlier in the project.

Although these challenges did not require major changes to the algorithm itself, they helped me realize how much additional work is involved in transforming a working prototype into a reproducible software project.

## Algorithmic Lessons

BFS was well suited to my research question because it provided a straightforward way to identify connected components and quantify changes in network connectivity. Its relatively simple implementation also made it easy to test and interpret.

One of the most interesting findings was that node degree did not necessarily correspond to a protein's importance in maintaining network connectivity. For example, removing FIGNL1, which has only three interactions, had the same impact on the connectivity metrics as removing H2BC3, which has 74 interactions. This helped me develop a better understanding of how the overall arrangement of edges and the availability of alternative paths influence graph connectivity.

I also gained a better appreciation for the difference between theoretical time complexity and practical performance. Although the repeated protein removal approach has a time complexity of O(V(V + E)), the full analysis took approximately 0.107 seconds on my biological dataset. For a network of this size, the simplicity and interpretability of the implementation outweighed the need for further optimization.

However, I recognize that this approach may not scale as efficiently to much larger networks. More specialized graph algorithms could identify articulation points without independently removing every vertex and recalculating connected components.

Finally, this project reinforced the importance of distinguishing computational results from biological conclusions. Identifying a protein as structurally important within a PPI network does not necessarily mean that it is biologically essential.

## Future Directions

There are several ways I would be interested in extending this project:

- Evaluate how different STRING confidence thresholds affect network connectivity and articulation point identification.
- Compare physical protein associations with broader functional association networks.
- Investigate the combined effects of removing multiple proteins rather than individual proteins.
- Incorporate additional network metrics, such as shortest path length, betweenness centrality, and network density.
- Compare the runtime of the repeated BFS approach against specialized articulation point algorithms on networks of varying sizes.
- Investigate the biological relationships between articulation points and the proteins that become disconnected following their removal.

I would also be interested in applying the same algorithm to other biological pathways to determine whether similar relationships between node degree and connectivity are observed.

## Generative AI Disclosure: 
I used Claude Opus 5.5 to assist with the following parts of this project:
1. **Data Collection:**  Navigating Reactome and STRING as reputable data sources and navigating their download and export options.
2. **Methodological Decisions:**  Discussing the choice of physical protein associations, confidence thresholds, STRING identifiers, and retention of isolated proteins
3. **Runtime Evaluation:** Developing a strategy for measuring runtime across multiple executions and discussing theoretical time and space complexity, since this is something I still struggle with. 
4. **Data Visualization:** Developing and refining Matplotlib figures.
5. **Troubleshooting:** Resolving Git issues, notebook imports, kernel selection, virtual environments, and package installation error. 
6. **Environment Setup:** Helped write environment setup instructions for README. 