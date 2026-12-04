# Rat Pathfinding

MEMBERS: Colin Neal (Genetic algorithm), Ethan Gentry (A* algorithm), Cage Beal (Brute Force)

Remy must reach the cheese while avoiding the preset obstacles. We compare A*, Genetic, and Brute force algorithms to see which one is the fastest and which one is the most efficient.

Remy starts on the top left (S) of an n x n grid and must navigate to the bottom right (C). The input is an n x n grid with a start point, end point, and obstacles. The output will be an optimal path from S to C. Each step moves one cell in 8 directions, never collides with an obstacle or leaves the grid, and at most uses 2n steps. The most optimal solution will be the path with the least steps taken. We also measure runtime.


### Brute Force

BFS uses a queue to look through cells in rings. Once a path is found, it uses that as its shortest path.

DFS uses a stack to follow one route and then backtracks. It returns the first path found even if it isnt the most optimal path.



### Genetic 

Candidate solutions are represented as an integer 0-7, which represents the direction the rat moves. After that is chosen, the rat evolves by using crossover and selection and elitism and mutation to take the best rats and put them into the next generation, splice 2 random rats, chance to mutate, and then keep doing that until there are enough next generation rats to redo the process. This goes on until all generations hav e run their course.



### A* 

We chose A* for its quick and accurate pathing ability. It tracks discovered paths and checked paths while updating neighbors until it reaches the goal.




These files need python installed to run correctly. 

```
py GARat.py

py Brute_Force.py

py AStarRemy.py
```


```
S 0 0 0 0
0 1 1 0 0
0 1 1 0 0
0 0 0 0 0
0 0 0 0 C

Remy's path (* = steps taken):
S 0 0 0 0
* 1 1 0 0
* 1 1 0 0
0 * * * 0
0 0 0 0 C
Steps: 6
Cells Explored: 8
Runtime: ... ms
```
## Experimental Results

The algorithms were evaluated using the following measurements:
- Path Length: The number of steps required to reach the goal, lower values indicate shorter paths.
- Cells Explored: The number of cells visited during the search, lower values indicate less search effort.
- Runtime: The average time required for an algorithm to complete.
- Success Rate: For the Genetic Algorithm, the percentage of runs that successfully found the goal.
(Genetic Algorithm was evaluated separately because it does not record cells explored. Average generation of first success was recorded instead)

The results showed that A\* provided the best overall balance between path length, search effort, and runtime. BFS consistently found shortest paths, but explored significantly more cells as grid size increased. DFS explored fewer cells than the other traditional search algorithms, but produced longer paths on the 10×10 and 50×50 grids. Genetic Algorithm performed well on smaller grids but became less reliable as grid size increased.
More detailed results with graphs can be found in the data folder.

###

Claude and ChatGPT were used for help with debugging, explanations on certain topics, and formatting in slides.



