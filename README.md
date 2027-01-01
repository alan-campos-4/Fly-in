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
    - [Pygame Representation](#pygame-representation)
2. [Intructions](#instructions)
    - [Commands](#commands)
    - [Map Files](#map-files)
3. [Algorithms](#algorithms)
    - [Pathinding Algorithm](#pathfinding-algorithm)
    - [Movement Algorithm](#movement-algorithm)
    - [Benchmarks](#benchmarks)
4. [Example](#example-program)
5. [Resources](#resources)
6. [Testing](#testing)
7. [TODO](#todo)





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

All errors found during file parsing will be handled by a *ParserError* and *ErrorMessage*. The latter will retrieve an message explaining the error, and the former will display the message and at what point in the file it occured. A *ErrorMessage*'s message will be either processed from a pydantic ValidationError, or taken from the `data/messages.json` file's list of predefined error messages.

**ParserError**

| Attribute | Type | Description |
|---|---|---|
| filename | str | the name of the file in which the error is found. |
| linenum  | str | the number of the line where the error is found. |
| message  | str | the error message. |

**ErrorMessage**

|  |  |  |
|--|--|--|
| message | str | the message that will be displayed for a given error. |
| by_key()        | def | Load the json file containing the error messages, try to find one with the key, and store it. |
| process() | def | Retrieve the error message of a Pydantic ValidationError and display it more clearly. |

For example, the line:
```txt
connection: fast_path1-merge_point
```
contains the name of a non-existant node, so this exception will be raised
```python
raise ErrorMessage.by_key('NODE_NOT_FOUND', node_name)  # node_name = 'fast_path1'
```
which will retrieve the error message:
```json
"NODE_NOT_FOUND": "Node with name {} could not be found",
```

The ErrorMessage will be caught by:
```python
except ErrorMessage as e:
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

### Pygame representation

...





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
...

Examples
```bash
make run ARGS="--map-file 0"
make run ARGS="--map-file=5 --verbose"
make run ARGS="-v --all -e"
```

#### Verbose output

...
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

In order for any graph to contain a path between any two nodes, the start and end nodes must have at least 1 neighbor, and the rest at least 2. If they have more, the edges between them could be removed and a path should still be possible. We call these *removable edges*, and we can use them to find alternate paths if they exist in a graph and a path has been found.

We can temporarily remove one of these edges and run the BFS algorithm again to try find an alternate path. All paths found are added to the Graph, alongside their *cost* and *space*.
- **costs**: such that costs[i] is the minimum amount of turns it would take for a drone to PASS through paths[i] (2 for restricted zones, 1 for the rest).
- **spaces**: such that spaces[i] is the total amount of drones that can inhabit  paths[i] (sum of all its nodes' capacity).

Based on these parameters, the paths are then sorted; lowest cost and highest spaces first. Then any paths whose length is bigger than that of the shortest path are discarded.

### Movement Algorithm

At initialization, all drones are assigned the first path in the list of paths found. Thanks to the sorting, this ensures they follow the best path possible.

#### Turn scheduling

After the paths are assigned, the drones will try to fly through the Graph in turns. Every turn will follow these actions:
1. All drones, in order (D1, then D2, then D3, etc.), will try to move to their next drone; changing the values of the node and edge lists accordingly.
2. Once all drones have tried to move, the drones who could succesfully move are represented in a new line in the output:
    - Every drone will be represented alongside the name of their new current position in the Graph.
    - If the drone is located in an edge, it will be represented alongside the two nodes connected by that edge.
3. If no single drone has moved this turn, an error is raised and the movement stops.
3. If there are drones that have not been delivered yet, continue to the next turn. If they have all been delivered, the movement is complete.

#### Path changing

####### TODO #######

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

Every map file has an optimum, the fewest turns physically possible given the map’s topology and capacity constraints. Staying within 25% of the optimum on every map is necessary to validate the project, and meeting them all exaclty is considered a bonus.

<table>
    <tr>
        <td>Difficulty</td>
        <td>Map name</td>
        <td>Optimal number of turns<br>(25% range)</td>
        <td>Best result</td>
    </tr>
    <tr>
        <td rowspan=3>easy</td>
        <td>01_linear_path.txt</td>
        <td>4 (5)</td><td>4</td>
    </tr>
    <tr>
        <td>02_simple_fork.txt</td>
        <td>4 (5)</td><td>4</td>
    </tr>
    <tr>
        <td>03_basic_capacity.txt</td>
        <td>4 (5)</td><td>4</td>
    </tr>
    <tr>
        <td rowspan=3>medium</td>
        <td>01_dead_end_trap.txt</td>
        <td>8 (10)</td><td>8</td>
    </tr>
    <tr>
        <td>02_circular_loop.txt</td>
        <td>10 (12)</td><td>10</td>
    </tr>
    <tr>
        <td>03_priority_puzzle.txt</td>
        <td>6 (7)</td><td>6</td>
    </tr>
    <tr>
        <td rowspan=3>hard</td>
        <td>01_maze_nightmare.txt</td>
        <td>13 (16)</td><td>13</td>
    </tr>
    <tr>
        <td>02_capacity_hell.txt</td>
        <td>16 (20)</td><td>16</td>
    </tr>
    <tr>
        <td>03_ultimate_challenge.txt</td>
        <td>26 (32)</td><td>26</td><
    </tr>
    <tr>
        <td>challenger</td>
        <td>01_the_impossible_dream.txt</td>
        <td>43 (54)</td><td>43</td>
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

Now we have 2 possible paths, each with their own cost and space. Since they are both the same length, they are kept.

|   | Path | Cost | Space |
|---|---|---|---|
| 0 | (0, 3, 4, 5, 6) | 5 | 6 |
| 1 | (0, 1, 2, 5, 6) | 6 | 5 |

With these, we can start with the traversal.

During traversal, all drones will will try to follow their assigned path. At initialization, the drones are assigned path 0.

Since paths 0 and 1 coincide in node 0, any drone located at node 0 that cannot advance to node 3 due to occupancy rules, will try to change to path 1 and follow it instead.

Our distribution will produce this output:
```
D1-fast_junction D2-fast_junction D3--start-slow_path1 
D1-fast_path D3-slow_path1 D4--start-slow_path1 D5-fast_junction 
D1-merge_point D2-fast_path D3-slow_path2 D4-slow_path1 
D1-goal D2-merge_point D3-merge_point D4-slow_path2 D5-fast_path 
D2-goal D3-goal D4-merge_point D5-merge_point 
D4-goal D5-goal 
6 turns (Full Marks)
```

If we run the same map file with the verbose flag enabled, we can see what happened and how more clearly. We can see the possible paths found, and which paths each drone followed to reach the end. 
```
Map file: ./maps/medium/03_priority_puzzle.txt
Graph creation done in 0.000282 seconds
Nodes:
  0: start  max: 5  zone: normal
  1: slow_path1  max: 1  zone: restricted
  2: slow_path2  max: 1  zone: normal
  3: fast_junction  max: 2  zone: priority
  4: fast_path  max: 1  zone: priority
  5: merge_point  max: 3  zone: normal
  6: goal  max: 5  zone: normal
Path finding done in 0.000112 seconds
Paths:
  (0 -> 3 -> 4 -> 5 -> 6)  Cost: 5  Space: 6
  (0 -> 1 -> 2 -> 5 -> 6)  Cost: 6  Space: 5
D1-fast_junction D2-fast_junction D3--start-slow_path1 
D1-fast_path D3-slow_path1 D4--start-slow_path1 D5-fast_junction 
D1-merge_point D2-fast_path D3-slow_path2 D4-slow_path1 
D1-goal D2-merge_point D3-merge_point D4-slow_path2 D5-fast_path 
D2-goal D3-goal D4-merge_point D5-merge_point 
D4-goal D5-goal 
Paths followed:
   D1, D2, D5 : [0, 3, 4, 5, 6]
   D3, D4 : [0, 1, 2, 5, 6]
Total turns: 6 (Full Marks)
Average moves per turn: 3.6667
Movement done in 0.033824 seconds
```

Here is a breakdown of what happens each turn:

1. D1 and D2 advance to *fast_junction*, filling it. The rest of the drones switch to path 1, but only D3 advances to the edge.
2. D1 advances to *fast_path* and D2 waits. D3 reaches *slow_path1* and D4 advances to the edge. Since D3 is occupying *slow_path1*, D5 switches back to path 0 and advances to *fast_junction*.
3. D1 reaches *merge_point* and D2 moves to *fast_path*. D3 advences to *slow_path2* D4 comes out of the edge to *slow_path1*. D5 cannot advance to *fast_path* because of D2.
4. D1 arrives at the *goal*. D2 and D3 reach *merge_point*. D4 and D5 advance.
5. D2 and D3 arrive at the *goal*. D4 and D5 advance to the *merge_point*.
6. D4 and D4 arrive at the *goal*.





## Resources

#### Documentation

- [uv - documentation](https://docs.astral.sh/uv)
- [Dijkstra's algorithm - Wikipedia](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm)
- [List of named colors - Matplotlib](https://matplotlib.org/stable/gallery/color/named_colors.html)
- [Print Text with Hex Color Codes - Colorist for Python](https://jakob-bagterp.github.io/colorist-for-python/reference/extended-colors/hex/#colorhexhex)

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

This section contains the results of considering and testing different approaches  during the elaboration of this project, and the conclusions drawn from them.

### All maps against their optimums

| Result | Meaning |
|---|---|
| <span style="color:green">Full Marks</span>   | Turns match the optimum exactly. |
| <span style="color:cyan">Pass</span>          | Turns are within the optimum's range. |
| <span style="color:orange">Below Optimum</span> | Turns are below the optimum. |
| <span style="color:red">Fail</span>          | Turns exceed the optimum and the range. |

This initial result is obtained if we let the drones follow the first path found by the BFS algorithm with no alternates.
```
# Only using one path
Map 0 : 4 turns (Full Marks)
Map 1 : 6 turns (Fail)
Map 2 : 4 turns (Full Marks)
Map 3 : 8 turns (Full Marks)
Map 4 : 10 turns (Full Marks)
Map 5 : 8 turns (Fail)
Map 6 : 13 turns (Full Marks)
Map 7 : 16 turns (Pass)
Map 8 : 26 turns (Full Marks)
Map 9 : 43 turns (Full Marks)
```

This approach fails for 2 maps. It, alongside the simmetrical designs of these failed maps, reinforce that multiple paths are necessary.

In map 7, due to the presence of priority nodes affecting pathfinding, the first path found is not actually the shortest, but the second shortest, which makes it take one more turn that it should.

The following is the results of applying the search for alternate paths and letting the drones change to a different path if capacity allows.
```txt
# Multiple paths allowed and Path changing
Map 0 : 4 turns (Full Marks)
Map 1 : 4 turns (Full Marks)
Map 2 : 4 turns (Full Marks)
Map 3 : 8 turns (Full Marks)
Map 4 : 10 turns (Full Marks)
Map 5 : 6 turns (Full Marks)
Map 6 : 12 turns (Below Optimum)
Map 7 : 12 turns (Below Optimum)
Map 8 : 27 turns (Pass)
Map 9 : 43 turns (Full Marks)
```

This produces the best result for most maps, but fails with 2 out 3 hard maps. From here, we try to limit the paths allowed for the drones to two.
```
# Two paths allowed and Path changing
Map 0 : 4 turns (Full Marks)
Map 1 : 4 turns (Full Marks)
Map 2 : 4 turns (Full Marks)
Map 3 : 8 turns (Full Marks)
Map 4 : 10 turns (Full Marks)
Map 5 : 6 turns (Full Marks)
Map 6 : 13 turns (Full Marks)
Map 7 : 11 turns (Below Optimum)
Map 8 : 26 turns (Full Marks)
Map 9 : 43 turns (Full Marks)
```

This approach solves maps 6 and 8, but still does not work with 7. To solve this, we can try to, during pathfinding, reject any alternate path that does not have the same length as the first one.
```
# Multiple paths (same length as the first) and Path changing
Map 0 : 4 turns (Full Marks)
Map 1 : 4 turns (Full Marks)
Map 2 : 4 turns (Full Marks)
Map 3 : 8 turns (Full Marks)
Map 4 : 10 turns (Full Marks)
Map 5 : 6 turns (Full Marks)
Map 6 : 13 turns (Full Marks)
Map 7 : 17 turns (Pass)
Map 8 : 26 turns (Full Marks)
Map 9 : 43 turns (Full Marks)
```

This is results in a Pass, but not a Full Marks. From this we can conclude that alternate paths longer than the first path should not be considered.

If we consider the alternate paths found throughout the maps, we can see that in maps 1 and 5 (where they are necessary) the alternate path is the same length as the first one. If we apply this rule after the pathfinding algorithm, conserve only the paths with the same length as the shortest one, we get this: 
```
# Multiple paths (same length as the shortest found) and Path changing
Map 0 : 4 turns (Full Marks)
Map 1 : 4 turns (Full Marks)
Map 2 : 4 turns (Full Marks)
Map 3 : 8 turns (Full Marks)
Map 4 : 10 turns (Full Marks)
Map 5 : 6 turns (Full Marks)
Map 6 : 13 turns (Full Marks)
Map 7 : 17 turns (Full Marks)
Map 8 : 26 turns (Full Marks)
Map 9 : 43 turns (Full Marks)
```



### Map 7 solutions

Despite the subject, it is possible to solve map 7 'Capacity Hell' in under 16 turns.
If we don't reject any of the paths found, alternate or not, and with randomly assigning a different path to drone that needs it, we obtain results like these:

```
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
Total turns: 9
```
```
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
Total turns: 10
```
```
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
Total turns: 11
```

None of these examples break any established rules in the subject, but all fall under the optimum for its map.
This is true for other maps, but this one has the largest difference between optimum (16) and lowest found (9).


## TODO

- README: regular output vs verbose output
- README: cli flags
- README: Pygame Representation
- README: colors

**
The grid is built such that for any node position (x,y), grid[y][x] will be a screen coordinate where the node will be drawn. These coordinates will be equidistant and centered on the screen.
For example, imagine a window with the following parameters:
        size = 800, 600
        nodes = [(0,0), (1,0), (2,1), (2,-1), (3,0), (4,0)]
    the resulting grid will be
        [[ (200,200) (300,200) (400,200) (500,200) (600,200) ],
         [ (200,300) (300,300) (400,300) (500,300) (600,300) ],
         [ (200,400) (300,400) (400,400) (500,400) (600,400) ]]
**

- Pygame:
    - place turn text
    - docstrings
- Pygame: make node radius scale with size
- Pygame: make font size scale with size
- Pygame: upgrade text wrapping
