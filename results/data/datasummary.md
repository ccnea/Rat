# Test Run Data Summary
### A*, BFS, and DFS

Values below are averages across the 10 runs for each grid size. Steps and cells explored were identical across all 10 runs for each algorithm/grid combination.

| Algorithm | Grid  | Avg. steps | Avg. cells explored | Avg. runtime (ms) | Runtime range (ms) |
| A*        | 5x5   | 6.0        | 8.0                 | 0.0278            | 0.022–0.062        |
| A*        | 10x10 | 12.0       | 25.0                | 0.0892            | 0.081–0.123        |
| A*        | 50x50 | 56.0       | 170.0               | 0.6657            | 0.622–0.800        |
| BFS       | 5x5   | 6.0        | 21.0                | 0.0353            | 0.033–0.045        |
| BFS       | 10x10 | 12.0       | 78.0                | 0.0927            | 0.089–0.112        |
| BFS       | 50x50 | 56.0       | 2010.0              | 2.6437            | 2.520–2.814        |
| DFS       | 5x5   | 6.0        | 7.0                 | 0.0311            | 0.026–0.074        |
| DFS       | 10x10 | 15.0       | 16.0                | 0.0371            | 0.036–0.038        |
| DFS       | 50x50 | 59.0       | 60.0                | 0.1515            | 0.142–0.181        |

### Genetic Algorithm

GA results are summarized separately because the source records runtime in seconds and does not report cells explored. A successful run is one with the rat found the cheese message. The recorded move count for runs considered unsuccessful are still included in the all-run move average.

| Grid  | Successful runs | Avg. moves (all 10 runs) | Move range (all runs) | Avg. moves (successful runs only) | Successful move range | Avg. runtime (seconds) |
| 5x5   | 10/10           | 6.0                      | 6–6                   | 6.0                               | 6–6                   | 0.0157                 |
| 10x10 | 10/10           | 12.3                     | 12–15                 | 12.3                              | 12–15                 | 0.0687                 |
| 50x50 | 8/10            | 73.2                     | 57–100                | 66.5                              | 57–83                 | 1.8903                 |

### GA generation results

| Grid  | Avg. generation w/ first success | Generation range |
| 5x5   | 2.5                              | 1–5              |
| 10x10 | 7.4                              | 3–16             |
| 50x50 | 72.5                             | 32–141           |

## Takeaways

1. A* provided the strongest balance of shortest-path results and reduced exploration among A*, BFS, and DFS in these tests.
2. BFS also found shortest paths, but explored many more cells than A* as grid size increased.
3. DFS minimized exploration, but its path was longer on the 10x10 and 50x50 grids.
4. The GA performed well on smaller grids but became less dependable on the 50x50 grid, where 2 of 10 runs did not report finding the goal.

## Source Files

- `AStar_10runs.txt`
- `bfs_10runs.txt`
- `dfs_10runs.txt`
- `ga_10runs.txt`
