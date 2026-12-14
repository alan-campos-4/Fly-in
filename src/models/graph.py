from pydantic import BaseModel, Field, model_validator
from typing_extensions import Self
from .node import Node
from .edge import Edge
# REMOVE
import networkx as nx
import matplotlib.pyplot as plt


class Graph(BaseModel):
    """A Graph is a non-linear data structure that consists of points,
    called nodes, and connections between those points, called edges.

    Variables:
        nodes:      all the nodes in this graph, stored in a dict, where the
                key is an increasing index, and the value is a Node object
                with the corresponding values.
        edges:      all the edges in this graph, stored in a dict, where the
                key is an increasing index, and the value is an Edge object
                with the corresponding values.
        start:      the index of this graph's starting node.
        end:        the index of this graph's ending node.
        nb_drones:  the number of drones that will travel through this graph.

        n_paths:    the number of valid paths.
        paths:      all the valid paths found between the start and end.
        costs:      the minimum cost, in turns, of each path.
        spaces:     the average space, in number of drones, of each path.
    """
    nodes: dict[int, Node]
    edges: dict[int, Edge]
    start: int = Field(ge=0)
    end: int = Field(ge=0)
    nb_drones: int = Field(ge=1)

    n_paths: int = Field(default=0)
    paths: list[tuple[int, ...]] = []
    costs: list[int] = []
    spaces: list[int] = []
    visual: list[list[int]] = []  # REMOVE

    @model_validator(mode='after')
    def check_model(self) -> Self:
        """Change the capacity of the special drones."""
        self.nodes[self.start].max_drones = self.nb_drones
        self.nodes[self.end].max_drones = self.nb_drones
        return self

    def add_path(self, path: tuple[int, ...], path_len: int) -> None:
        """Adds the given path to the Graph's list, and assigns
        its costs and space."""
        cost = 0
        for p in path:
            node = self.nodes[p]
            if node.zone.value == 'restricted':
                cost += 2
            else:
                cost += 1
        self.costs.append(cost)
        if path_len > 2:
            space_total = 0
            for p in path:
                if p != self.start and p != self.end:
                    space_total += node.max_drones
            self.spaces.append(int(space_total / (path_len - 2)))
        else:
            self.spaces.append(self.nb_drones)
        self.paths.append(path)
        self.n_paths += 1

    def sort_paths(self) -> None:
        """Sort the Graph's paths by its costs and spaces."""
        sorted_lists = sorted(zip(self.costs, self.spaces, self.paths))
        self.paths = [s[2] for s in sorted_lists]
        self.costs = [s[0] for s in sorted_lists]
        self.spaces = [s[1] for s in sorted_lists]

    def print_paths(self) -> None:
        """Display the paths in the output."""
        print("Paths: ")
        for i in range(self.n_paths):
            print(f"{self.paths[i]}  "
                  f"Cost: {self.costs[i]}  Space: {self.spaces[i]}")

    def clean_paths(self) -> None:
        """..."""

        def all_exist(a, b) -> bool:
            """..."""
            return all(e in a for e in b)

        print("pppp")
        print(self.paths)
        priority_nodes = [i for i, n in self.nodes.items()
                          if n.zone.value == 'priority']
        if len(priority_nodes) > 0:
            valid_paths = [p for p in self.paths
                           if all_exist(p, priority_nodes)]
            self.paths = valid_paths
            self.n_paths = len(valid_paths)
        # print(self.paths)
        if self.n_paths > 1:
            base_len = len(self.paths[0])
            base_cost = self.costs[0]
            paths = [self.paths[i] for i in range(self.n_paths)
                     if not (self.costs[i] > base_cost + 2 or
                     len(self.paths[i]) > base_len + 2)]
            self.paths = paths
            self.n_paths = len(paths)   
        print(self.paths)

    # ====================
    # REMOVE
    # ====================

    def addEdge(self, a: int, b: int) -> None:
        """Add an edge to the visual list."""
        temp = [a, b]
        self.visual.append(temp)

    def visualize(self) -> None:
        """Visualize the graph."""
        for edge in self.edges.values():
            self.addEdge(edge.node_a, edge.node_b)
        G = nx.Graph()
        G.add_edges_from(self.visual)
        nx.draw_networkx(G)
        plt.show()
