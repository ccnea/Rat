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


Genetic
----------------------
5x5 Map
Original Grid:
S 0 0 0 0
0 1 1 0 0
0 1 1 0 0
0 0 0 0 0
0 0 0 0 C

Starting Genetic Algorithm :)

Generation:  0 Best Fitness:  244.0 Steps:  7
Generation 2 rat found the cheese! Ratkind has been saved!:D
But can we find it faster???
Generation:  5 Best Fitness:  100000000298.0 Steps:  6
Generation:  10 Best Fitness:  100000000298.0 Steps:  6
Generation:  15 Best Fitness:  100000000298.0 Steps:  6

HOLY MOLY! THEY SAVED THE RAT UNIVERSE IN 6 STEPS!!

Grid Showing Rat's Path:
S * * 0 0
0 1 1 * 0
0 1 1 * 0
0 0 0 0 *
0 0 0 0 C

Number of Moves: 6
Runtime: 0.0865 seconds


Brute Force
-----------------------------------------------------
create_grid_5x5: 5x5  (BFS)
S 0 0 0 0
0 1 1 0 0
0 1 1 0 0
0 0 0 0 0
0 0 0 0 C
Start: (0, 0) Goal: (4, 4)

Remy's total path (* = steps taken):
S 0 0 0 0
* 1 1 0 0
* 1 1 0 0
0 * * * 0
0 0 0 0 C
Steps: 6
Cells Explored: 21
Runtime: 0.330 ms




create_grid_5x5: 5x5  (DFS)
S 0 0 0 0
0 1 1 0 0
0 1 1 0 0
0 0 0 0 0
0 0 0 0 C
Start: (0, 0) Goal: (4, 4)

Remy's total path (* = steps taken):
S * * 0 0
0 1 1 * 0
0 1 1 0 *
0 0 0 * 0
0 0 0 0 C
Steps: 6
Cells Explored: 7
Runtime: 0.602 ms


A*
---------------------------------------------

Remy's path (* = steps taken):
S 0 0 0 0
* 1 1 0 0
* 1 1 0 0
0 * * * 0
0 0 0 0 C
Steps: 6
Cells Explored: 8
Runtime: 0.157 ms



Claude and ChatGPT were used for help with debugging, explanations on certain topics, and formatting in slides.



