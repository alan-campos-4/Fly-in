from blessed import Terminal
from pydantic import BaseModel, Field, model_validator
from typing_extensions import Self
from typing import TypeAlias
from .models import Graph, Node, Edge, Drone
from .errors import MovementError
from .output import apply_color


"""A TurnPositions is a list of length nb_drones where every element is
the current location of Drone in the Graph """
TurnPositions: TypeAlias = list[int]


class TravelSimulation(BaseModel):
	"""A Simulation of all the drones being flown through the Graph.

		turns:	the turns taken by this simulation.
		path:	the shortest path between the start and end.
		drones:	a list containing the Drones that will traverse the Graph.
		turn_states:	the TurnPositions within the Graph in every turn.
	"""
	nodes: list[Node]
	edges: list[Edge]
	path: tuple[int, ...]
	n_drones: int
	turn_states: list[TurnPositions] = []

	@model_validator(mode='after')
	def check_model(self) -> Self:
		"""Initialize the state list, with all drones located at the start"""
		self.turn_states.append([self.path[0]] * self.n_drones)
		return self

	def build_path(self) -> tuple[int, ...]:
		"""Create a path based on the available nodes and edges.
		
		Make the drones travel per turns. 
		"""
		while 1:
			# start from the previous turn
			new_state = [pos for pos in self.state[-1]]

	def display(self) -> None:
		for s in self.turn_states:
			print(s)


def find_edge_to_travel(edges: list[Edge],
						curr_node: int, next_node: int) -> int:
	"""Return the index of the edge that connects the two nodes given."""
	for ind, edge in enumerate(edges):
		na = edge.node_a
		nb = edge.node_b
		if curr_node == na and next_node == nb:
			return ind
		elif curr_node == nb and next_node == na:
			return ind
	raise MovementError("No edge found")


def is_node_available(nodes: list[Node], node: int) -> bool:
	"""Return True is the node given has enough space to let another
	drone travel to it."""
	return nodes[node].max_drones - nodes[node].curr_drones > 0


def is_edge_traversable(edges: list[Edge], edge: int) -> bool:
	"""Return True if the edge given has enough capacity to let another
	drone travel through it."""
	return edges[edge].max_link_capacity - edges[edge].occupancy > 0


def display_drones(term: Terminal, drones: list[Drone], names: list[str],
				   colors: list[str]) -> None:
	"""Print the drones that moved in this turn with their current node.
	If the node is located in an edge, print its previous and next nodes.

	Args:
		term:       the initialized Terminal object.
		drones:     the drones that moved this turn.
		names:      the names of each node in the Graph.
		colors:     the colors of each node in the Graph.
	"""
	for d in drones:
		print(f"{d}-", end='')
		if d.curr_node != -1:
			print(apply_color(term, names[d.curr_node],
							  colors[d.curr_node]), end='')
		else:
			print(apply_color(term, f"-{names[d.prev_node]}",
							  colors[d.prev_node]), end='')
			print(apply_color(term, f"-{names[d.next_node]}",
							  colors[d.next_node]), end='')
		print(" ", end='')
	print()


def travel(g: Graph, verbose: bool, hide: bool) -> tuple[int, int, int]:
	"""Make the drones travel through the Graph following their assigned paths.

	Create the list of drones from the list of drone paths, depending on
	the value of the multipath flag.

	The movement follows turn scheduling. In every turn, each drone tries
	to move to the next node in its path. The drones that successfully move
	are displayed in the output.

	Args:
		g:          the Graph object.
		verbose:    if True, display each drone's assigned path.
		hide:       if True, not display all the drones that move each turn.

	Returns:
		the number of turns taken, the total amount movements made,
			and the amount of turns in which no drone moved.

	Raises:
		MovementError:  if the drones cannot move for several turns.
	"""
	nodes = g.nodes
	edges = g.edges
	node_names = [n.name for n in nodes]
	node_colors = [n.color for n in nodes]

	# Create the list of drones.
	# drones = [Drone(ind=i) for i in range(n_drones)]

	simul = TravelSimulation(nodes=g.nodes, edges=g.edges, path=g.path,
							 n_drones=g.nb_drones)
	print("Path 0", simul.build_path())

	t = -1
	moved_total = 0
	# Set the end node as empty, after all drones have finished.
	nodes[g.end].curr_drones = 0
	return t, moved_total
