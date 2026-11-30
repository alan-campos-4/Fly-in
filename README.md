*This project has been created as part of the 42 curriculum by alvespin.*

# FLY-IN

<div align="center">
    <img src="assets/graph.svg" width="50%">
</div>
<br>


## Table of Contents

1. [Description](#description)
2. [Intructions](#instructions)
3. [Resources](#resources)


## Description

### File Parsing

The parsing function will read the file:

```txt
# Medium Level 1: Dead end trap - drones might get stuck
nb_drones: 5

start_hub: start 0 0 [color=green]
hub: junction 1 0 [color=yellow max_drones=2]
hub: dead_end 1 1 [color=red]
hub: correct_path 2 0 [color=blue]
hub: intermediate 3 0 [color=blue]
end_hub: goal 4 0 [color=green]

connection: start-junction [max_link_capacity=2]
connection: junction-dead_end
connection: junction-correct_path
connection: correct_path-intermediate
connection: intermediate-goal
```

And return the following structure:

|  |  |
|--|--|
| nodes | {<br>0: (start, 0, 0, green, normal, 0, 1),<br>1: (junction, 1, 0, yellow, normal, 0, 2),<br>2: (dead_end, 1, 1, red, normal, 0, 1),<br>3: (correct_path, 2, 0, blue, normal, 0, 1),<br>4: (intermediate, 3, 0, blue, normal, 0, 1),<br>5: (goal, 4, 0, green,  normal, 0, 1),<br>} |
| edges | {<br>0: (0, 1, 0, 2),<br>1: (1, 2, 0, 1),<br>2: (1, 3, 0, 1),<br>3: (3, 4, 0, 1),<br>4: (4, 5, 0, 1),<br>}
| start     | 0 |
| end       | 5 |
| nb_drones | 5 |

### Pathfinding Algorithm

The first step in creating a path between the start and end nodes is to use the BFS (Breath First Search) algorithm. For this we start with an adjacency list: a list with each node in the graph and all its neighbors. 

Given the example map file, the adjacency list will look like this:

```
0: 1
1: 2, 3
2: 1
3: 1
4: 3
5: 4
```

The algorithm then iterates through all the nodes and examines its neighbors. If a neighbor hasn't been found before, assign the current node as its parent, and mark it as being the distance of the current node + 1.

Given the example map file, the result will be like this:

|  |  |  |  |  |  |  |
|--|--|--|--|--|--|--|
| Nodes  | 00 | 01 | 02 | 03 | 04 | 05 |
| parent | -1 | 00 | 01 | 01 | 03 | 04 |
| dist   | 00 | 01 | 02 | 02 | 03 | 04 |

- **parent**:   such that parent[i] is the parent of i, meaning it will be the previous node to i in the path. It will be used to obtain the path.
- **dist**:     such that dist[i] is the distance of i to the start node. Due to the implementation of the algorithm, if dist[end] has not been set, it means the end node could not be reached through its neighbors, and a path is not possible.

To get the shortest path, we simply iterate through the parent array starting from the end.
- For node 5, its parent is 4.
- For node 4, its parent is 3.
- For node 3, its parent is 1.
- For node 1, its parent is 0.
- 0 is the start.

The path is (0, 1, 3, 4).

#### Additional paths

In order for graph to contain a path between any two nodes, the start and end nodes must have at least 1 neighbor, and the rest at least 2. If they have more, the edges between them could be removed and a path should still be possible. We call these *removable edges*, and we can use them to find alternate paths if they exist in a graph and a path has been found.

Imagine the following adjacency list:
```
0: 1, 3, 
1: 0, 2, 
2: 1, 5, 
3: 0, 4, 
4: 3, 5, 
5: 2, 4, 6, 
6: 5
```
where start is 0, end is 6, and the first path is `(0, 3, 4, 5, 6)`.

Following our selection process, we find the edges (0,1), (0,3), (5,2), (5,4) and (5,6) to be removable.
We can temporarily remove one of these edges and run the BFS algorithm again to try find an alternate path.

- With (0,1), (5,2) or (5,4) removed, the path will be the same as the first one.
- With (0,3) removed, we get the alternate path `(0, 1, 2, 5, 6)`.
- With (5,6) removed, since 6 only has one neighbor, no path is possible.


#### Pathfinding limitations

- **Blocked zones**: nodes marked with this zonetype are excluded from the adjancency list before pathfinding starts, thus preventing them from being used in the algorithm.

- **Priority zones**: nodes marked with this zonetype are checked during pathfinding and assigned as the parent of a node when appropiate.

//////////////
- **Restricted zones**: nodes marked with this zonetype make the drone travelling towards it wait for a turn, i.e.: it doesn't move to the next node until the drone tries to move again in the following turn. This is achieved with a specific attribute that is set during the first turn and checked at the beginning of the second. Additionally, their presence will make a path less likely to be assigned to a drone.

/////////////

### Movement Algorithm

Variables used during movement:
```
Node
    max_drones:     the maximum amount of drones that can occupy this node.
    curr_drones:    the amount of drones occupying this node.

Edge
    occupancy:          the amount of drones passing through this edge.
    max_link_capaciy:   the maximum amount of drones that can pass through this edge simultaniously.

Drone
    pos:        the position of this drone within its path.
    curr_node:  the node this drone is located at.
    next_node:  the node this drone will try to move in the next turn.
    prev_node:  the node this drone was located at in the previous turn.
    prev_edge:  the edge this drone went through in the previous turn.
    delivered:  True if this drone has arrived at the end node.
    in_transit: True if this drone is traversing a restricted zone.
```

The movement starts after setting every drone's current node as the start. Every drone's current and next node is set at initialization.
From then on until the simulation ends, every turn, every drone will follow these actions.

**For any two nodes**

1. Check if the next node has enough space for it.
2. Check if the edge to traverse has enough space for it.
3. If one of the checks fails, the drones does not move.
4. If both checks are true, then it is able to move.
5. Occupy the edge to traverse. If this is not the start, free up space in the previous edge.
6. Update the drone's variables.
    - the previous node is now the current one.
    - the current node is now the next node.
    - the next node is the following one from the path.
7. Decrease the occupancy of the previous node and increase the current one's.
8. The drone is marked as 'moved'.
9. If it has now reached the end, free up space in the previous edge.

**Move to a restricted node**

1st turn
1. Check if the next node has enough space for it.
2. Check if the edge to traverse has enough space for it.
3. If one of the checks fails, the drone does not move.
3. If both checks are true, then it is able to move.
5. Occupy the edge to traverse. If this is not the start, free up space in the previous edge.
6. Update the drone's variables.
    - the previous node is now the current one.
    - the current node is -1.
7. The drone is in transit.
8. The drone is marked as 'moved'.

2nd turn

9. Check if the next node has enough space for it.
10. If it is not available, the drone does not move.
11. If it is, update the drone's variables.
    - the previous node is now the current one.
    - the current node is now the next node.
    - the next node is the following one from the path.
4. Decrease the occupancy of the previous node and increase the current one's.
5. The drone is no longer in transit.
6. The drone is marked as 'moved'.
7. If it has now reached the end, free up space in the previous edge.

## Instructions

### Commands

To install all the dependencies in an environment use this command:
```bash
make install
```

To run the program use this command:
```bash
make run
```

The command has the following flags:

    --map_file N    Select a specific map file (1,9).
    --log           Show all the paths found and assigned.

Examples
```bash
make run ARGS="--map_file=0"
make run ARGS="--map_file=5 --log"
make run ARGS="--log --map_file=9"
```

If you do not enter a map file with the flag, you will be prompted to select one at the start of the program:

```txt
 0. easy/01_linear_path.txt
 1. easy/02_simple_fork.txt
 2. easy/03_basic_capacity.txt
 3. medium/01_dead_end_trap.txt
 4. medium/02_circular_loop.txt
...
Select an option: 
```

### Example Programs

#### Normal traversal

Running the command `make run ARGS="--map_file=4"` will result in this output:
```
D1-loop_a D2-loop_a 
D1-loop_b D2-loop_b D3-loop_a D4-loop_a 
D1-loop_b-exit_point D4-loop_d D5-loop_a 
D1-exit_point D3-loop_b D4-loop_c D5-loop_d D6-loop_a 
D1-goal D2-loop_b-exit_point D5-loop_c D6-loop_d 
D2-exit_point D4-loop_b D6-loop_c 
D2-goal D3-loop_b-exit_point 
D3-exit_point D5-loop_b 
D3-goal D4-loop_b-exit_point 
D4-exit_point D6-loop_b 
D4-goal D5-loop_b-exit_point 
D5-exit_point 
D5-goal D6-loop_b-exit_point 
D6-exit_point 
D6-goal 
15 turns
```
This is a display of all the movements executed by the drones, where each line is a new turn, and the number of turns at the end.
In the 1st turn, drones D1 and D2 move to *loop_a*. In the next turn, those two move on to *loop_b*, and D3 and D4 take their place.

#### Restricted traversal

Running the command `make run ARGS="--map_file=5"` will result in this output:
```
D1-fast_junction D3--start-slow_path1 
D1-fast_path D2-fast_junction D3-slow_path1 
D1-merge_point D2-fast_path D3-slow_path2 D4--start-slow_path1 D5-fast_junction 
D1-goal D2-merge_point D3-merge_point D4-slow_path1 D5-fast_path 
D2-goal D3-goal D4-slow_path2 D5-merge_point 
D4-merge_point D5-goal 
D4-goal 
Total turns: 7
```
We can observe there are nodes whose output indicates they are between two nodes, such as D3 in the 1st turn. This is because the node it is travelling towards, *slow_path1* in this case, is a restricted area.

#### Verbose output

Running the command `make run ARGS="--map_file=5 --log"` will result in this output:
```
Map file: maps/medium/03_priority_puzzle.txt
Graph creation done in 0.001385 seconds
Path finding done in 0.000128 seconds
Paths:
(0, 3, 4, 5, 6)  [5 | 3]
(0, 1, 2, 5, 6)  [6 | 3]
Assigned:
Drone D1 will take path 0
Drone D2 will take path 0
Drone D3 will take path 1
Drone D4 will take path 1
Drone D5 will take path 0

D1-fast_junction D3--start-slow_path1
D1-fast_path D2-fast_junction D3-slow_path1
D1-merge_point D2-fast_path D3-slow_path2 D4--start-slow_path1 D5-fast_junction
D1-goal D2-merge_point D3-merge_point D4-slow_path1 D5-fast_path
D2-goal D3-goal D4-slow_path2 D5-merge_point
D4-merge_point D5-goal
D4-goal
Total turns: 7
Average moves per turn: 3.1429
Turns with no movement: 0
Movement done in 0.000349 seconds
```
This will display which path has been taken by which drone, extra data on the drone's movement, and how much time has every part of the program taken.

#### Map Files

These are all the pre-made map available for testing.

0. easy / 01_linear_path.txt
1. easy / 02_simple_fork.txt
2. easy / 03_basic_capacity.txt
3. medium / 01_dead_end_trap.txt
4. medium / 02_circular_loop.txt
5. medium / 03_priority_puzzle.txt
6. hard / 01_maze_nightmare.txt
7. hard / 02_capacity_hell.txt
8. hard / 03_ultimate_challenge.txt
9. challenger / 01_the_impossible_dream.txt

#### Benchmarks

<table>
    <tr>
        </td><td rowspan=2>Difficulty</td><td rowspan=2>Map name</td><td rowspan=2>Shortest path (nodes)</td><td>Best result (turns)</td><td>Best result (turns)</td>
    </tr>
    <tr>
        <td>Single path</td><td>Multiple paths</td>
    </tr>
    <tr>
        <td rowspan=3>easy</td><td>01_linear_path.txt</td><td>4</td><td>4</td><td>4</td>
    </tr>
    <tr>
        <td>02_simple_fork.txt</td><td>4</td><td>6</td><td>5</td>
    </tr>
    <tr>
        <td>03_basic_capacity.txt</td><td>4</td><td>4</td><td>4</td>
    </tr>
    <tr>
        <td rowspan=3>medium</td><td>01_dead_end_trap.txt</td><td>5</td><td>8</td><td>8</td>
    </tr>
    <tr>
        <td>02_circular_loop.txt</td><td>5</td><td>15</td><td>15</td>
    </tr>
    <tr>
        <td>03_priority_puzzle.txt</td><td>5</td><td>8</td><td>7</td>
    </tr>
    <tr>
        <td rowspan=3>hard</td><td>01_maze_nightmare.txt</td><td>7</td><td>14</td><td>13</td>
    </tr>
    <tr>
        <td>02_capacity_hell.txt</td><td>6</td><td>16</td><td>13</td>
    </tr>
    <tr>
        <td>03_ultimate_challenge.txt</td><td>13</td><td>32</td><td>26</td>
    </tr>
    <tr>
        <td>challenger</td><td>01_the_impossible_dream.txt</td><td>16</td><td>91</td><td>90</td>
    </tr>
</table>




## Resources

#### Guides

- [Introduction to Graphs in Python](https://www.geeksforgeeks.org/python/introduction-to-graphs-in-python/)
- [Breadth First Search for a Graph in Python](https://www.geeksforgeeks.org/python/python-program-for-breadth-first-search-or-bfs-for-a-graph/)

#### Documentation

- [uv documentation](https://docs.astral.sh/uv/)
- [Dijkstra's_algorithm](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm/)
- [Difference Between List and Tuple in Python](https://www.geeksforgeeks.org/python/python-difference-between-list-and-tuple/)

#### Projects

- [Fly-in by megyant](https://github.com/megyant/42_Fly-in)

#### IA

The AI chatbot Claude was used to resolve incedental problems and unexpected results. No code was provided.
