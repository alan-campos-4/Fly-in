import pygame
from .draw import draw_edge, draw_node, render_wrapped_text, draw_drone
from .transform import get_node_positions, transform_radius, adjust_values, get_middle_point
from .actors import DroneActor
from src.models import Graph, Drone


class Window:
    """."""

    def __init__(self, caption, size, nodes, edges, drone_actors, max_t,
                 fps=60, flags=0) -> None:
        """..."""
        pygame.display.set_caption(caption)
        self.surface = pygame.display.set_mode(size, flags)
        self.rect = self.surface.get_rect()
        self.clock = pygame.time.Clock()
        self.running = False
        self.delta = 0
        self.fps = fps
        self.turn = 0
        self.max_turns = max_t
        self.nodes = nodes
        self.edges = edges
        self.drone_actors = drone_actors
        self.text_color = 'black'
        self.bg_color = 'white'
        adjust_values(self.nodes)
        self.x_grid_size = max([n.x for n in self.nodes]) + 1
        self.y_grid_size = max([n.y for n in self.nodes]) + 1
        x_eq_points = get_node_positions(size[0], self.x_grid_size)
        y_eq_points = get_node_positions(size[1], self.y_grid_size)
        for n in self.nodes:
            n.x = int(x_eq_points[n.x])
            n.y = int(y_eq_points[n.y])
        if self.x_grid_size > 15 or self.y_grid_size > 15:
            node_font_size = 25 - int(max(self.x_grid_size, self.y_grid_size) / 2)
        else:
            node_font_size = 25
        self.node_font = pygame.font.Font(None, size=node_font_size)
        self.drone_font = pygame.font.Font(None, size=20)
        self.turn_font = pygame.font.Font(None, size=50)
        self.drone_img = pygame.image.load('assets/drone.svg')

    def main_loop(self):
        """..."""
        self.running = True
        while self.running:

            self.on_draw()

            prev_turn = self.turn
            no_movement = all(not d.moving for d in self.drone_actors)

            for event in pygame.event.get():
                self.on_event(event, no_movement)

            if self.turn != prev_turn:
                print(f"Turn {self.turn}")
                for drone in self.drone_actors:
                    self.make_drone_move(drone)

            pygame.display.flip()
            self.delta = self.clock.tick(self.fps) * 0.001

    def on_event(self, event, no_movement):
        """..."""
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
    
    def on_draw(self):
        """..."""
        self.surface.fill(self.bg_color)

        # Draw all the edges
        for e in self.edges:
            na = self.nodes[e.node_a]
            nb = self.nodes[e.node_b]
            draw_edge(self.surface, na.get_pos(), nb.get_pos(), self.text_color)
        # Draw all the nodes with their names and colors.
        for n in self.nodes:
            px = n.x
            py = n.y
            col = n.color
            radius = transform_radius(self.x_grid_size, self.y_grid_size)
            text_area = radius * 2 - 20
            if col == 'rainbow':
                draw_node(self.surface, px, py, 'red', radius)
                draw_node(self.surface, px, py, 'orange', int(radius * 0.8))
                draw_node(self.surface, px, py, 'yellow', int(radius * 0.6))
                draw_node(self.surface, px, py, 'green', int(radius * 0.4))
            else:
                draw_node(self.surface,  px, py, col, radius)
            if col == 'black':
                render_wrapped_text(self.surface, px, py, n.name, self.node_font,
                                    'white', text_area)
            else:
                render_wrapped_text(self.surface, px, py, n.name, self.node_font,
                                    self.text_color, text_area)
        # Draw all the drones and control their movement.
        for d in self.drone_actors:
            d.movement()
            draw_drone(self.surface, d, self.drone_font)

    def set_drones_on_start(self) -> None:
        """..."""
        for d in self.drone_actors:
            x, y = self.nodes[d.tracker[self.turn]].get_pos()
            d.set_pos(x, y)

    def make_drone_move(self, drone) -> None:
        """..."""
        new_node = drone.tracker[self.turn]
        if new_node == -1:
            prev_node = drone.tracker[self.turn - 1]
            next_node = drone.tracker[self.turn + 1]
            prev_c = self.nodes[prev_node].get_pos()
            next_c = self.nodes[next_node].get_pos()
            new_pos = get_middle_point(next_c, prev_c)
        else:
            new_pos = self.nodes[new_node].get_pos()
        print(f"{drone.name}:  {new_node} {new_pos}")
        drone.start_moving(new_pos)




def launch_game(g: Graph, drones: list[Drone], max_turns: int) -> None:
    """Launch the game."""

    drone_actors = [DroneActor(name=str(d), tracker=d.turn_tracker)
                    for d in drones]
    """
    for p in drone_actors:
        x, y = g.nodes[p.tracker[self.turn]].get_pos()
        p.set_pos(x, y)
    """
    pygame.init()
    window = Window("Fly-in", (1500, 900), g.nodes, g.edges, drone_actors, max_turns)
    window.set_drones_on_start()
    window.main_loop()
    pygame.quit()
