*This project has been created as part of the 42 curriculum by alvespin.*

# FLY-IN

<div align="center">
    <img src="assets/graph.svg" width="50%">
</div>
<br>


## Table of Contents

1. [Description](#description)
    - [Structure](#structure)
    - [File Parsing](#file-parsing)
    - [Program Ouput](#program-ouput)
2. [Intructions](#instructions)
    - [Commands](#commands)
    - [Map Files](#map-files)
3. [Algorithms](#algorithms)
    - [Pathinding Algorithm](#pathfinding-algorithm)
    - [Movement Algorithm](#movement-algorithm)
    - [Benchmarks](#benchmarks)
4. [Example](#example-program)
5. [Resources](#resources)





## Description

This project involves graph pathfinding and traversal. A Graph is a non-linear data structure that consists of points, called Nodes, and connections between those points, called Edges. In this project Graphs will be weighted (the Nodes of an Edges can be traversed in any direction) and undirected (each Edge will have a value that affects traversal).

This program will:
1. Build a Graph from a map file, from the provided selection or made by the user.
2. Find the shortest path between the start and end Nodes, and any possible alternate paths.
3. Make a series of Drones traverse the Graph following that path or paths.

### Structure

#### Class diagrams

**Graph**

| Variable | Type | Description |
|--|--|--|
| nodes     | dict[int, Node] | all the Nodes in this Graph.
| edges     | dict[int, Edge] | all the Edges in this Graph, stored in a dict.
| start     | int | the index of this Graph's starting node.
| end       | int | the index of this Graph's ending node.
| nb_drones | int | the number of drones that will travel through this Graph.
| n_paths | int | the number of valid paths.
| paths   | list[tuple[int]] | all the valid paths found between the start and end.
| costs   | list[int]        | the minimum cost, in turns, of each path.
| spaces  | list[int]        | the average space, in number of drones, of each path.

**Node**

|  |  |  |
|--|--|--|
| name  | str       | the name of this node, unique to each one.
| x     | int       | the x position of this node.
| y     | int       | the y position of this node.
| zone  | ZoneTypes | the zone this node is located in.
| color | str       | the color of this node.
| max_drones  | int | the maximum amount of drones that can occupy this node.
| curr_drones | int | the amount of drones occupying this node.

**Edge**

|  |  |  |
|--|--|--|
| node_a | int | the index of the first node in this edge.
| node_b | int | the index of the second node in this edge.
| occupancy        | int | the amount of drones PASSing through this edge.
| max_link_capaciy | int | the maximum amount of drones that can occupy this edge.

**Drone**

|  |  |  |
|--|--|--|
| ind  | int | the index of this drone.
| path | tuple[int] | the path this drone will go through.
| pos  | int | the position of this drone within its path.
| curr_node  | int | the index of the node this drone is located at.
| next_node  | int | the index of the node this drone will try to move in the next turn.
| prev_node  | int | the index of the node this drone was located at in the previous turn.
| prev_edge  | int | the index of the edge this drone went through in the previous turn.
| delivered  | bool | True if this drone has arrived at the end node.
| in_transit | bool | True if this drone is traversing a restricted zone.

#### ZoneTypes

**Normal zone**: the default value, they do not affect the program.

**Blocked zones**: nodes marked with this zonetype are excluded from the adjancency list before pathfinding starts, thus preventing them from being used in the algorithm.

**Priority zones**: nodes marked with this zonetype are checked during pathfinding and assigned as the parent of a node when appropiate.

**Restricted zones**: nodes marked with this zonetype make the drone travelling towards it wait for a turn, i.e.: it doesn't move to the next node until the drone tries to move again in the following turn. This is achieved with a specific attribute that is set during the first turn and checked at the beginning of the second. Additionally, their presence will make a path less likely to be assigned to a drone.

### File Parsing

The program receives a map file from the `maps/` folder and tries to parse it. It will read every line in the file, and if an error is found, it will be displayed in the output with a message, the file it originated from, and the line it occured in.

#### Parsing Error Handling

All errors found during file parsing will be handled by a *ParserError* and *ParserMessage*. The latter will retrieve an message explaining the error, and the former will display the message and at what point in the file it occured. A *ParserMessage*'s message will be either processed from a pydantic ValidationError, or taken from the `data/messages.json` file's list of predefined error messages.

**ParserError**

| Attribute | Type | Description |
|---|---|---|
| filename | str | the name of the file in which the error is found. |
| linenum  | str | the number of the line where the error is found. |
| message  | str | the error message. |

**ParserMessage**

|  |  |  |
|--|--|--|
| message | str | the message that will be displayed for a given error. |
| by_key()        | def | Load the json file containing the error messages, try to find one with the key, and store it. |
| process_error() | def | Retrieve the error message of a Pydantic ValidationError and display it more clearly. |

For example, the line:
```txt
connection: fast_path1-merge_point
```
contains the name of a non-existant node, so this exception will be raised
```python
raise ParserMessage.by_key('NODE_NOT_FOUND', node_name)  # node_name = 'fast_path1'
```
which will retrieve the error message:
```json
"NODE_NOT_FOUND": "Node with name {} could not be found",
```

The ParserMessage will be caught by:
```python
except ParserMessage as e:
    raise ParserError(filepath, linenum, e.message)
```
which will caught in the `main()` function, resulting in this final display:
```txt
An error was found in file '03_priority_puzzle.txt' at line 17:
    Node with name fast_path1 could not be found.
```

### Program Ouput

#### Normal traversal

```
D1-loop_a D2-loop_a 
D1-loop_b D2-loop_b D3-loop_a D4-loop_a 
D1-loop_b-exit_point D4-loop_d D5-loop_a 
```
This is a display of all the movements executed by the drones, where each line is a new turn, and the number of turns at the end.
In the 1st turn, drones D1 and D2 move to *loop_a*. In the next turn, those two move on to *loop_b*, and D3 and D4 take their place.

#### Restricted traversal

```
D1-fast_junction D3--start-slow_path1 
D1-fast_path D2-fast_junction D3-slow_path1 
```
We can observe there are nodes whose output indicates they are between two nodes, such as D3 in the 1st turn. This is because the node it is travelling towards, *slow_path1* in this case, is a restricted area.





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

    -m, --map-file M    Select a specific map file by its index.
    -a, --all           Run the program with all available map files.
    -e, --evaluate      Check that the program follows the optimal number of turns.
    -v, --verbose       Show the verbose output.

Examples
```bash
make run ARGS="--map-file 0"
make run ARGS="--map-file=5 --verbose"
make run ARGS="-v --all -e"
```

#### Verbose output

```
D1-fast_junction D3--start-slow_path1
D1-fast_path D2-fast_junction D3-slow_path1
...
Total turns: 7
Average moves per turn: 3.1429
Turns with no movement: 0
Movement done in 0.000349 seconds
```
This will display which path has been taken by which drone, extra data on the drone's movement, and how much time has every part of the program taken.

### Map Files

These are all the pre-made map files available for testing.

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





## Algorithms

### Pathfinding Algorithm

The first step in creating a path between the start and end nodes is to use the BFS (Breath First Search) algorithm. For this we start with an adjacency list (a list of sets where each element of the list represents a node, and each element in the set is a neighbor of that node).

The algorithm then iterates through all the nodes and examines its neighbors, as it builds two arrays.

- **parent**:   such that parent[i] is the parent of i, meaning it will be the previous node to i in the path, and the parent of start is -1. It will be used to obtain the path.
- **dist**:     such that dist[i] is the distance of i to the start node. Due to the implementation of the algorithm, if dist[end] has not been set, it means the end node could not be reached through its neighbors, and a path is not possible.

If a neighbor hasn't been found before, assign the current node as its parent, and mark it as being the distance of the current node + 1.

To get the shortest path, we follow these steps starting with the end as the current node, and already on the path. 
- Check for the current node's parent.
- If the current node's parent is -1, stop.
- If it is not, add it to the path
- Repeat the loop with current node's parent as the current node.

#### Additional paths

In order for graph to contain a path between any two nodes, the start and end nodes must have at least 1 neighbor, and the rest at least 2. If they have more, the edges between them could be removed and a path should still be possible. We call these *removable edges*, and we can use them to find alternate paths if they exist in a graph and a path has been found.

We can temporarily remove one of these edges and run the BFS algorithm again to try find an alternate path. All paths found are added to the Graph, alongside their *cost* and *space*.
- **costs**: such that costs[i] is the minimum amount of turns it would take for a drone to PASS through paths[i] (2 for restricted zones, 1 for the rest).
- **spaces**: such that spaces[i] is the average amount of drones that can PASS through paths[i] (sum of all node's max_drones divided by the length of the path).

Based on these parameters, the paths are then sorted; lowest cost and highest spaces first, which will leave the list of available paths like this:

### Movement Algorithm

#### Path selection

Before the drone can start moving, they must be assigned a path. This can be done with a simple loop if there is only one path or more paths than drones. In the more complex maps, we can find a few paths for a large number of drones, and it is necessary to properly distribute them.

Firstly, every path is given a *limit*: an amount of drones that should be assigned; which will equal the number of drones times the path's space divided by the sum of the space of all paths. From here a loop will iterate through every drone to assing it a path, and will switch to the next path once the path's limit has been reached.

If after the first loop there are drones which have not been assigned a path, we repeat it without checking for the limit, and just giving each drone a different path.

At initialization, all drones are given their assigned path. Their 'current node' is set as the start of their path, and their 'next node' is the one following it.

#### Turn scheduling

After the paths are selected, the drones will try to fly through the Graph in turns. Every turn will follow these actions:
1. All drones, in order (D1, then D2, then D3, etc.), will try to move to their next drone; changing the values of the node and edge lists accordingly.
2. Once all drones have tried to move, the drones who could succesfully move are represented in a new line in the output:
    - Every drone will be represented alongside the name of their new current position in the Graph.
    - If the drone is located in an edge, it will be represented alongside the two nodes connected by that edge.
3. If no single drone has moved this turn, an error is raised and the movement stops.
3. If there are drones that have not been delivered yet, continue to the next turn. If they have all been delivered, the movement is complete.

#### Movement action

The steps every drone takes during a turn.

<table>
    <thead><tr>
        <td colspan="2"><b>Moving between any two nodes</b></td>
    </tr></thead>
    <tbody>
    <tr>
        <td>1 turn</td>
        <td>
        1. Check if the next node has enough space for it.<br>
        2. Check if the edge to traverse has enough space for it.<br>
        3. If one of the checks fails, the drones does not move.<br>
        4. If both checks are true, then it is able to move.<br>
        5. Occupy the edge to traverse, and store it as the 'previous' one.<br>
        6. Update the drone's variables.<br>
        &emsp;- the previous node is now the current one.<br>
        &emsp;- the current node is now the next node.<br>
        &emsp;- the next node is the following one from the path.<br>
        &emsp;- if the new current node is the end node, mark the drone as 'delivered'.<br>
        7. Decrease the occupancy of the previous node and increase the current one's.<br>
        8. The drone is marked as 'moved'.<br>
        9. Free up space in the previous edge.<br>
        </td>
    </tr>
    </tbody>
</table>


<table>
    <thead><tr>
        <td colspan="2"><b>Moving to a restricted zone</b></td>
    </tr></thead>
    <tbody>
    <tr>
        <td>1st turn</td>
        <td>
        1. Check if the next node has enough space for it.<br>
        2. Check if the edge to traverse has enough space for it.<br>
        3. If one of the checks fails, the drone does not move.<br>
        3. If both checks are true, then it is able to move.<br>
        5. Occupy the edge to traverse, and store it as the 'previous' one.<br>
        6. Update the drone's variables.<br>
        &emsp;- the previous node is now the current one.<br>
        &emsp;- the current node is -1.<br>
        7. The drone is in transit.<br>
        8. The drone is marked as 'moved'.<br>
        </td>
    </tr>
    <tr>
        <td>2nd turn</td>
        <td>
        9. Check if the next node has enough space for it.<br>
        10. If there is not space, the drone get stuck in transit and an exception is raised.<br>
        11. If there is, update the drone's variables.<br>
        &emsp;- the previous node is now the current one.<br>
        &emsp;- the current node is now the next node.<br>
        &emsp;- the next node is the following one from the path.<br>
        &emsp;- if the new current node is the end node, mark the drone as 'delivered'.<br>
        12. Decrease the occupancy of the previous node and increase the current one's.<br>
        13. The drone is no longer in transit.<br>
        14. The drone is marked as 'moved'.<br>
        15. Free up space in the previous edge.<br>
        </td>
    </tr>
    </tbody>
</table>

### Benchmarks

<table>
    <tr>
        <td>Difficulty</td>
        <td>Map name</td>
        <td>Optimal number of turns<br>(25% range)</td>
        <td>Best result<br>(single path)</td>
        <td>Best result<br>(multipath)</td>
    </tr>
    <tr>
        <td rowspan=3>easy</td>
        <td>01_linear_path.txt</td>
        <td>4 (5)</td><td>4</td><td>4</td>
    </tr>
    <tr>
        <td>02_simple_fork.txt</td>
        <td>4 (5)</td><td>6</td><td>5</td>
    </tr>
    <tr>
        <td>03_basic_capacity.txt</td>
        <td>4 (5)</td><td>4</td><td>4</td>
    </tr>
    <tr>
        <td rowspan=3>medium</td>
        <td>01_dead_end_trap.txt</td>
        <td>8 (10)</td><td>8</td><td>8</td>
    </tr>
    <tr>
        <td>02_circular_loop.txt</td>
        <td>10 (12)</td><td>10</td><td>10</td>
    </tr>
    <tr>
        <td>03_priority_puzzle.txt</td>
        <td>6 (7)</td><td>8</td><td>6</td>
    </tr>
    <tr>
        <td rowspan=3>hard</td>
        <td>01_maze_nightmare.txt</td>
        <td>13 (16)</td><td>13</td><td>14</td>
    </tr>
    <tr>
        <td>02_capacity_hell.txt</td>
        <td>16 (20)</td><td>16</td><td>13</td>
    </tr>
    <tr>
        <td>03_ultimate_challenge.txt</td>
        <td>26 (32)</td><td>26</td><td>27</td>
    </tr>
    <tr>
        <td>challenger</td>
        <td>01_the_impossible_dream.txt</td>
        <td>43 (54)</td><td>43</td><td>44</td>
    </tr>
</table>





## Example Program

For this example will run the program with the file **03_priority_puzzle.txt**, found on the `maps/medium/` directory, which visually represented at the top of this README.md. Here are its contents:

```txt
nb_drones: 5

start_hub: start 0 0 [color=green]
hub: slow_path1 1 -1 [zone=restricted color=red]
hub: slow_path2 2 -1 [color=red]
hub: fast_junction 1 0 [zone=priority color=blue max_drones=2]
hub: fast_path 2 0 [zone=priority color=blue]
hub: merge_point 3 0 [color=yellow max_drones=3]
end_hub: goal 4 0 [color=green]

connection: start-slow_path1
connection: start-fast_junction
connection: slow_path1-slow_path2
connection: slow_path2-merge_point
connection: fast_junction-fast_path
connection: fast_path-merge_point
connection: merge_point-goal [max_link_capacity=2]
```

The parsing function will create a Graph wil the following data:

<table>
    <tbody>
    <tr>
        <td>nodes</td>
        <td>
            {<br>
            &emsp;0: (start, 0, 0, green, normal, 0, 1),<br>
            &emsp;1: (slow_path1, 1, -1, red, restricted, 0, 1),<br>
            &emsp;2: (slow_path2, 2, -1, red, normal, 0, 1),<br>
            &emsp;3: (fast_junction, 1, 0, blue, priority, 0, 2),<br>
            &emsp;4: (fast_path, 2, 0, blue, priority, 0, 1),<br>
            &emsp;5: (merge_point, 3, 0, yellow, normal, 0, 3),<br>
            &emsp;6: (goal, 4, 0, green,  normal, 0, 1),<br>
            }
        </td>
    </tr>
    <tr>
        <td>edges</td>
        <td>
            {<br>
            &emsp;0: (0, 1, 0, 1),<br>
            &emsp;1: (0, 3, 0, 1),<br>
            &emsp;2: (1, 2, 0, 1),<br>
            &emsp;3: (2, 5, 0, 1),<br>
            &emsp;4: (3, 4, 0, 1),<br>
            &emsp;5: (4, 5, 0, 1),<br>
            &emsp;6: (5, 6, 0, 2),<br>
            }
        </td>
    </tr>
    <tr>
        <td>start</td><td>0</td>
    </tr>
    <tr>
        <td>end</td><td>5</td>
    </tr>
    <tr>
        <td>nb_drones</td><td>6</td>
    </tr>
    </tbody>
</table>

Given this file, the adjacency list will look like this:
```
0: 1, 3, 
1: 0, 2, 
2: 1, 5, 
3: 0, 4, 
4: 3, 5, 
5: 2, 4, 6, 
6: 5
```
from which the BFS algorithm builds its parent and dist arrays.
|  |  |  |  |  |  |  |  |
|--|--|--|--|--|--|--|--|
| Nodes  | 00 | 01 | 02 | 03 | 04 | 05 | 06 |
| parent | -1 | 00 | 01 | 00 | 03 | 04 | 05 |
| dist   | 00 | 01 | 02 | 01 | 02 | 03 | 04 |

This will result in a list of numbers [6, 5, 4, 3, 0]. If we reverse it we get the path from start to end, which is `(0, 3, 4, 5, 6)`.

With the primary path done we can look for alternate paths. We find the edges (0,1), (0,3), (5,2) and (5,4) to be removable. (5,6) is not counted since 6 has no other edges.
- With (0,1) or (5,2) removed, the path will be the same as the first one.
- With (0,3) or (5,4) removed, we get the alternate path `(0, 1, 2, 5, 6)`.

Now we have 2 possible paths, each with their own cost and space. 

|   | Path | Cost | Space |
|---|---|---|---|
| 0 | (0, 3, 4, 5, 6) | 5 | 3 |
| 1 | (0, 1, 2, 5, 6) | 6 | 3 |

For our case, where we have 5 drones, this will produce the current assignment: 

|   | Path | Cost | Space | Limit | Drones |
|---|---|---|---|---|---|
| 0 | (0, 3, 4, 5, 6) | 5 | 3 | 2 | D1, D2 |
| 1 | (0, 1, 2, 5, 6) | 6 | 3 | 2 | D3, D4 |

Since D5 is left after the first loop, it will be assigned to the first path.

|   | Path | Drones |
|---|---|---|
| 0 | (0, 3, 4, 5, 6) | D1, D2, D5 |
| 1 | (0, 1, 2, 5, 6) | D3, D4     |

Now that all the drones have their path, we can let them fly through the Graph.

These drones, following their assigned path, will produce this output:
```
D1-fast_junction D2-fast_junction D3-start--slow_path1 
D1-fast_path D3-slow_path1 D4-start--slow_path1 D5-fast_junction 
D1-merge_point D2-fast_path D3-slow_path2 D4-slow_path1 
D1-goal D2-merge_point D3-merge_point D4-slow_path2 D5-fast_path 
D2-goal D3-goal D4-merge_point D5-merge_point 
D4-goal D5-goal 
6 turns
```

If we run the same map file with the verbose flag enabled, we will see the same movement result, with added information; such as the paths found and which drones they were assigned to. 
```
Map file: ./maps/medium/03_priority_puzzle.txt
Graph creation done in 0.000359 seconds
Path finding done in 0.000129 seconds
Paths:
(0, 3, 4, 5, 6)  Cost: 5  Space: 3
(0, 1, 2, 5, 6)  Cost: 6  Space: 3
D1 will follow path 0
D2 will follow path 0
D3 will follow path 1
D4 will follow path 1
D5 will follow path 0

D1-fast_junction D2-fast_junction D3-start--slow_path1 
D1-fast_path D3-slow_path1 D4-start--slow_path1 D5-fast_junction 
D1-merge_point D2-fast_path D3-slow_path2 D4-slow_path1 
D1-goal D2-merge_point D3-merge_point D4-slow_path2 D5-fast_path 
D2-goal D3-goal D4-merge_point D5-merge_point 
D4-goal D5-goal 
Total turns: 6
Average moves per turn: 3.6667
Turns with no movement: 0
Movement done in 0.000411 seconds
```





## Resources

#### Documentation

- [uv - documentation](https://docs.astral.sh/uv)
- [Dijkstra's algorithm - Wikipedia](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm)

#### Guides

- [Introduction to Graphs in Python - GeeksforGeeks](https://www.geeksforgeeks.org/python/introduction-to-graphs-in-python/)
- [Breadth First Search for a Graph in Python - GeeksforGeeks](https://www.geeksforgeeks.org/python/python-program-for-breadth-first-search-or-bfs-for-a-graph/)
- [Difference Between List and Tuple in Python - GeeksforGeeks](https://www.geeksforgeeks.org/python/python-difference-between-list-and-tuple/)

#### Projects

- [Fly-in by megyant - GitHub](https://github.com/megyant/42_Fly-in)

#### Support

- [Fly-In 42 Editor](https://evaristoc.github.io/flyin42-editor/)

#### IA

The AI chatbot Claude was used to resolve incedental problems and unexpected results. No code was provided.






## Testing

#### Maps with only one path

Map 0 easy/01_linear_path.txt : 4 turns (FM)
Map 1 easy/02_simple_fork.txt : 6 turns (Fail)
Map 2 easy/03_basic_capacity.txt : 4 turns (FM)
Map 3 medium/01_dead_end_trap.txt : 8 turns (FM)
Map 4 medium/02_circular_loop.txt : 10 turns (FM)
Map 5 medium/03_priority_puzzle.txt : 8 turns (Fail)
Map 6 hard/01_maze_nightmare.txt : 13 turns (FM)
Map 7 hard/02_capacity_hell.txt : 16 turns (FM)
Map 8 hard/03_ultimate_challenge.txt : 26 turns (FM)
Map 9 challenger/01_the_impossible_dream.txt : 43 turns (FM)

### Maps with two paths and path changing

Map 0 easy/01_linear_path.txt : 4 turns (FM)
Map 1 easy/02_simple_fork.txt : 4 turns (FM)
Map 2 easy/03_basic_capacity.txt : 4 turns (FM)
Map 3 medium/01_dead_end_trap.txt : 8 turns (FM)
Map 4 medium/02_circular_loop.txt : 10 turns (FM)
Map 5 medium/03_priority_puzzle.txt : 6 turns (FM)
Map 6 hard/01_maze_nightmare.txt : 13 turns (FM)
Map 7 hard/02_capacity_hell.txt : 11 turns (Below Optimum)
Map 8 hard/03_ultimate_challenge.txt : 26 turns (FM)
Map 9 challenger/01_the_impossible_dream.txt : 43 turns (FM)

#### Maps with more than two paths and path changing

Map 0 easy/01_linear_path.txt : 4 turns (FM)
Map 1 easy/02_simple_fork.txt : 4 turns (FM)
Map 2 easy/03_basic_capacity.txt : 4 turns (FM)
Map 3 medium/01_dead_end_trap.txt : 8 turns (FM)
Map 4 medium/02_circular_loop.txt : 10 turns (FM)
Map 5 medium/03_priority_puzzle.txt : 6 turns (FM)
Map 6 hard/01_maze_nightmare.txt : 12 turns (Below Optimum)
Map 7 hard/02_capacity_hell.txt : 12 turns (Below Optimum)
Map 8 hard/03_ultimate_challenge.txt : 27 turns (P)
Map 9 challenger/01_the_impossible_dream.txt : 43 turns (FM)

#### Maps with two paths that contain all priority nodes

Map easy/01_linear_path.txt      4 turns (FM)
Map easy/02_simple_fork.txt      4 turns (FM)
Map easy/03_basic_capacity.txt   4 turns (FM)
Map medium/01_dead_end_trap.txt      8 turns (FM)
Map medium/02_circular_loop.txt      11 turns (P)
Map medium/03_priority_puzzle.txt    8 turns (Fail)
Map hard/01_maze_nightmare.txt       14 turns (P)
Map hard/02_capacity_hell.txt        18 turns (P)
Map hard/03_ultimate_challenge.txt   27 turns (P)
Map challenger/01_the_impossible_dream.txt   43 turns (FM)



#### Map 7 with only one path

This is, seemingly, the intented output.

D1-gate3 
D1-waiting_area3 D2-gate3 
D1-convergence D2-waiting_area3 D3-gate3 
D1-final_bottleneck D2-convergence D3-waiting_area3 D4-gate3 
D1-goal D2-final_bottleneck D3-convergence D4-waiting_area3 D5-gate3 
D2-goal D3-final_bottleneck D4-convergence D5-waiting_area3 D6-gate3 
D3-goal D4-final_bottleneck D5-convergence D6-waiting_area3 D7-gate3 
D4-goal D5-final_bottleneck D6-convergence D7-waiting_area3 D8-gate3 
D5-goal D6-final_bottleneck D7-convergence D8-waiting_area3 D9-gate3 
D6-goal D7-final_bottleneck D8-convergence D9-waiting_area3 D10-gate3 
D7-goal D8-final_bottleneck D9-convergence D10-waiting_area3 D11-gate3 
D8-goal D9-final_bottleneck D10-convergence D11-waiting_area3 D12-gate3 
D9-goal D10-final_bottleneck D11-convergence D12-waiting_area3 
D10-goal D11-final_bottleneck D12-convergence 
D11-goal D12-final_bottleneck 
D12-goal 

All : [0, 3, 6, 12, 13, 14]
16 turns (Full Marks)

#### Map 7 with two paths and path changing

D1-gate3 D2-gate2 
D1-waiting_area3 D2-waiting_area2 D3-gate3 D4-gate2 
D1-convergence D2-priority_bypass2 D3-waiting_area3 D4-waiting_area2 D5-gate3 D6-gate2 
D1-final_bottleneck D2-convergence D3-convergence D4-priority_bypass2 D5-waiting_area3 D6-waiting_area2 D7-gate3 D8-gate2 
D1-goal D2-final_bottleneck D3-final_bottleneck D4-convergence D5-convergence D6-priority_bypass2 D7-waiting_area3 D8-waiting_area2 D9-gate3 D10-gate2 
D2-goal D3-goal D4-final_bottleneck D5-final_bottleneck D6-convergence D7-convergence D8-priority_bypass2 D9-waiting_area3 D10-waiting_area2 D11-gate3 D12-gate2 
D4-goal D5-goal D6-final_bottleneck D7-final_bottleneck D8-convergence D9-convergence D10-priority_bypass2 D11-waiting_area3 D12-waiting_area2 
D6-goal D7-goal D8-final_bottleneck D9-final_bottleneck D10-convergence D11-convergence D12-priority_bypass2 
D8-goal D9-goal D10-final_bottleneck D11-final_bottleneck D12-convergence 
D10-goal D11-goal D12-final_bottleneck 
D12-goal 

D1, D3, D5, D7, D9, D11 : [0, 3, 6, 12, 13, 14]
D2, D4, D6, D8, D10, D12 : [0, 2, 5, 11, 12, 13, 14]
11 turns (Below Optimum)

#### Map 7 with four paths, selected at random, and path changing

Due to the random selection, this result is inconsistent

D1-gate3 D2-gate1 D3-gate2 
D1-waiting_area3 D2-waiting_area1 D3-waiting_area2 D4-gate3 D5-gate1 D7-gate2 
D1-convergence D2-priority_bypass1 D3-priority_bypass2 D4-waiting_area3 D5-waiting_area1 D6-gate3 D7-waiting_area2 D8-gate1 D11-gate2 
D1-final_bottleneck D2-priority_bypass2 D3-convergence D4-convergence D5-priority_bypass1 D6-waiting_area3 D7-priority_bypass2 D8-waiting_area1 D9-gate3 D11-waiting_area2 D12-gate2 
D1-goal D2-convergence D3-final_bottleneck D4-final_bottleneck D5-priority_bypass2 D6-convergence D7-convergence D8-priority_bypass1 D9-waiting_area3 D10-gate3 D11-priority_bypass2 D12-waiting_area2 
D2-final_bottleneck D3-goal D4-goal D5-convergence D6-final_bottleneck D7-final_bottleneck D8-priority_bypass2 D9-convergence D10-waiting_area3 D11-convergence D12-priority_bypass2 
D2-goal D5-final_bottleneck D6-goal D7-goal D8-convergence D9-final_bottleneck D10-convergence D11-final_bottleneck D12-convergence 
D5-goal D8-final_bottleneck D9-goal D10-final_bottleneck D11-goal D12-final_bottleneck 
D8-goal D10-goal D12-goal 

D1, D4, D6, D9, D10 : [0, 3, 6, 12, 13, 14]
D2, D5, D8 : [0, 1, 4, 10, 11, 12, 13, 14]
D3, D7, D11, D12 : [0, 2, 5, 11, 12, 13, 14]
Total turns: 9 (Below Optimum)


D1-gate3 D2-gate1 D4-gate2 
D1-waiting_area3 D3-gate3 D4-waiting_area2 D5-gate2 
D1-convergence D2-waiting_area1 D3-waiting_area3 D4-priority_bypass2 D5-waiting_area2 D6-gate3 D7-gate1 D11-gate2 
D1-final_bottleneck D2-priority_bypass1 D3-convergence D4-convergence D5-priority_bypass2 D6-waiting_area3 D7-waiting_area1 D8-gate3 D9-gate1 D11-waiting_area2 
D1-goal D2-priority_bypass2 D3-final_bottleneck D4-final_bottleneck D5-convergence D6-convergence D7-priority_bypass1 D8-waiting_area3 D9-gate2 D10-gate3 D11-priority_bypass2 
D2-convergence D3-goal D4-goal D5-final_bottleneck D6-final_bottleneck D7-priority_bypass2 D8-convergence D9-waiting_area2 D10-waiting_area3 D11-convergence D12-gate3 
D2-final_bottleneck D5-goal D6-goal D7-convergence D8-final_bottleneck D9-priority_bypass2 D10-convergence D11-final_bottleneck D12-waiting_area3 
D2-goal D7-final_bottleneck D8-goal D9-convergence D10-final_bottleneck D11-goal D12-convergence 
D7-goal D9-final_bottleneck D10-goal D12-final_bottleneck 
D9-goal D12-goal 

D1, D3, D6, D8, D10, D12 : [0, 3, 6, 12, 13, 14]
D2, D7 : [0, 1, 4, 10, 11, 12, 13, 14]
D4, D5, D11 : [0, 2, 5, 11, 12, 13, 14]
D9 : [0, 1, 2, 5, 11, 12, 13, 14]
Total turns: 10 (Below Optimum)


D1-gate3 D2-gate2 D3-gate1 
D1-waiting_area3 D2-waiting_area2 D3-gate2 D4-gate3 D5-gate1 
D1-convergence D2-priority_bypass2 D3-waiting_area2 D4-waiting_area3 D5-waiting_area1 D6-gate3 D7-gate2 D8-gate1 
D1-final_bottleneck D2-convergence D3-priority_bypass2 D4-convergence D5-priority_bypass1 D6-waiting_area3 D7-waiting_area2 D8-gate2 D9-gate3 D10-gate1 
D1-goal D2-final_bottleneck D3-convergence D4-final_bottleneck D5-priority_bypass2 D6-convergence D7-priority_bypass2 D8-waiting_area2 D9-waiting_area3 D10-waiting_area1 D11-gate3 D12-gate1 
D2-goal D3-final_bottleneck D4-goal D5-convergence D6-final_bottleneck D7-convergence D8-priority_bypass2 D9-convergence D10-priority_bypass1 D11-waiting_area3 D12-waiting_area1 
D3-goal D5-final_bottleneck D6-goal D7-final_bottleneck D8-convergence D9-final_bottleneck D10-priority_bypass2 D11-convergence D12-priority_bypass1 
D5-goal D7-goal D8-final_bottleneck D9-goal D10-convergence D11-final_bottleneck D12-priority_bypass2 
D8-goal D10-final_bottleneck D11-goal D12-convergence 
D10-goal D12-final_bottleneck 
D12-goal 

D1, D4, D6, D9, D11 : [0, 3, 6, 12, 13, 14]
D2, D7 : [0, 2, 5, 11, 12, 13, 14]
D3, D8 : [0, 1, 2, 5, 11, 12, 13, 14]
D5, D10, D12 : [0, 1, 4, 10, 11, 12, 13, 14]
Total turns: 11 (Below Optimum)


