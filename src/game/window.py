import pygame
from src.models import Node, Edge
from .draw import draw_edge, draw_node, draw_drone, render_text, render_wrapped_text
from .transform import get_node_positions, transform_radius, get_middle_point
from .actors import DroneActor


class Window():
    """
    A window ...

    Variables:
        surface:        the screen where the objects will be displayed.
        rect:           the rectangular area of the surface.
        clock:          the clock.
        delta:          ...
        fps:            the frame per second...
        running:        whether the Pygame program is running.
        turn:           the current movement turn (0 - max_turns).
        max_turns:      the maximum amount of turns.
        nodes:          the Graph's nodes.
        edges:          the Graph's edges.
        drone_actors:   the Pygame program's drone actors.
        text_color:     the color of the text.
        bg_color:       the color of the background
        grid:           a grid that stores all the possible screen coordinates
                            where a node can be drawn in, according to
                            their position.
        x_grid_size:    the amount of coordinates the grid has in the X axis.
        y_grid_size:    the amount of coordinates the grid has in the Y axis.
        node_font:      the font used to represent the node names.
        drone_font:     the font used to represent the drone names.
        turn_font:      the font used to represent the current turn.
    """

    def __init__(self, caption: str, size: tuple[int, int], nodes: list[Node],
                 edges: list[Edge], drone_actors: list[DroneActor], max_t: int,
                 fps: int = 60, flags: int = 0) -> None:
        """..."""
        pygame.display.set_caption(caption)
        self.surface = pygame.display.set_mode(size, flags)
        self.rect = self.surface.get_rect()
        self.clock = pygame.time.Clock()
        self.delta = 0.0
        self.fps = fps
        self.running = False
        self.turn = 0
        self.max_turns = max_t
        self.nodes = nodes
        self.edges = edges
        self.drone_actors = drone_actors
        self.text_color = 'black'
        self.bg_color = 'white'
        self.x_grid_size = max([n.x for n in self.nodes]) + 1
        self.y_grid_size = max([n.y for n in self.nodes]) + 1
        self.build_grid()
        max_grid_size = max(self.x_grid_size, self.y_grid_size)
        if max_grid_size > 15:
            node_font_size = 25 - int(max_grid_size / 2)
        else:
            node_font_size = 25
        self.node_font = pygame.font.Font(None, size=node_font_size)
        self.drone_font = pygame.font.Font(None, size=20)
        self.turn_font = pygame.font.Font(None, size=50)
        self.set_drone_coordinates()

    # =============================================
    #   MAIN LOOP
    # =============================================

    def main_loop(self) -> None:
        """The main loop."""
        self.running = True
        while self.running:

            self.on_draw()

            prev_turn = self.turn
            no_movement = all(not d.moving for d in self.drone_actors)

            for event in pygame.event.get():
                self.on_event(event, no_movement)

            if self.turn != prev_turn:
                for drone in self.drone_actors:
                    curr_coord = drone.get_pos()
                    new_coord = drone.coordinates[self.turn]
                    if curr_coord != new_coord:
                        drone.start_moving(new_coord)

            pygame.display.flip()
            self.delta = self.clock.tick(self.fps) * 0.001

    # =============================================
    #   LOOPING FUNCTIONS
    # =============================================

    def on_event(self, event: pygame.Event, no_movement: bool) -> None:
        """Check the events executed and perform the necesarry actions.
        - If the 'x' button is clicked or the 'q' key is pressed,
            stop the program.
        - If the 'Right' or 'Left' key is pressed, and all the actors areç
            stationary, and the limits allow, change the turn.
        """
        if event.type == pygame.QUIT:
            self.running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                self.running = False
            if event.key == pygame.K_LEFT and no_movement:
                if self.turn > 0:
                    self.turn -= 1
            if event.key == pygame.K_RIGHT and no_movement:
                if self.turn < self.max_turns:
                    self.turn += 1

    def on_draw(self) -> None:
        """Display everything on the screen."""
        # Draw the background
        self.surface.fill(self.bg_color)
        # Draw the turn display.
        render_text(self.surface, (100, 100), f"Turn {self.turn}", self.turn_font, self.text_color)
        # Draw all the edges
        for e in self.edges:
            pos_a = self.get_coords_from_node(e.node_a)
            pos_b = self.get_coords_from_node(e.node_b)
            draw_edge(self.surface, pos_a, pos_b, self.text_color)
        # Draw all the nodes with their names and colors.
        for n in self.nodes:
            pos = self.get_coords_from_pos(n.get_pos())
            col = n.color
            radius = transform_radius(self.x_grid_size, self.y_grid_size)
            text_area = radius * 2 - 20
            if col == 'rainbow':
                draw_node(self.surface, pos, 'red', radius)
                draw_node(self.surface, pos, 'orange', int(radius * 0.8))
                draw_node(self.surface, pos, 'yellow', int(radius * 0.6))
                draw_node(self.surface, pos, 'green', int(radius * 0.4))
                draw_node(self.surface, pos, 'blue', int(radius * 0.2))
            else:
                draw_node(self.surface,  pos, col, radius)
            if col == 'black':
                render_wrapped_text(self.surface, pos, n.name,
                                    self.node_font, 'white', text_area)
            else:
                render_wrapped_text(self.surface, pos, n.name,
                                    self.node_font, self.text_color, text_area)
        # Draw all the drones and control their movement.
        for d in self.drone_actors:
            d.movement()
            draw_drone(self.surface, d, self.drone_font)

    # =============================================
    #   INITIALIZING FUNCTIONS
    # =============================================

    def build_grid(self) -> None:
        """Build the grid where the Graph nodes will be placed in."""
        size = self.surface.get_size()
        x_eq_points = get_node_positions(size[0], self.x_grid_size)
        y_eq_points = get_node_positions(size[1], self.y_grid_size)
        self.grid = []
        for y in y_eq_points:
            grid_x = []
            for x in x_eq_points:
                grid_x.append((int(x), int(y)))
            self.grid.append(grid_x)

    def set_drone_coordinates(self) -> None:
        """Store in every drone actor all the possible coordinates it can be
        drawn in, and place them at the start."""
        for d in self.drone_actors:
            for i in range(len(d.tracker)):
                if d.tracker[i] == -1:
                    prev_coord = self.get_coords_from_node(d.tracker[i - 1])
                    next_coord = self.get_coords_from_node(d.tracker[i + 1])
                    new_coord = get_middle_point(prev_coord, next_coord)
                else:
                    new_coord = self.get_coords_from_node(d.tracker[i])
                d.coordinates.append(new_coord)
            d.set_pos(d.coordinates[0])

    # =============================================
    #   GRID COORDINATE FUNCTIONS
    # =============================================

    def get_coords_from_node(self, index: int) -> tuple[int, int]:
        """Return the screen coordinates from a given node."""
        pos = self.nodes[index].get_pos()
        return self.get_coords_from_pos(pos)

    def get_coords_from_pos(self, pos: tuple[int, int]) -> tuple[int, int]:
        """Return the screen coordinate from the given node position."""
        return self.grid[pos[1]][pos[0]]
