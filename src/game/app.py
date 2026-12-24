import pygame
from .draw import draw_edge, draw_node, render_wrapped_text, draw_drone
from .transform import get_node_positions, transform_radius, adjust_values, get_middle_point
from .parameters import Parameters
from .actors import DroneActor
from src.models import Graph, Drone


def launch_game(g: Graph, drones: list[Drone], max_turns: int) -> None:
    """Launch the game."""

    nodes = g.nodes
    edges = g.edges
    adjust_values(nodes)
    x_set_size = max([n.x for n in nodes]) + 1
    y_set_size = max([n.y for n in nodes]) + 1

    p = Parameters(screen_size=(1500, 900), grid_size=(x_set_size, y_set_size))

    n_drones = len(drones)

    x_eq_points = get_node_positions(p, 0)
    y_eq_points = get_node_positions(p, 1)

    for n in nodes:
        n.x = int(x_eq_points[n.x])
        n.y = int(y_eq_points[n.y])

    pygame.init()
    screen = pygame.display.set_mode(p.screen_size)
    clock = pygame.time.Clock()

    if x_set_size > 15 or y_set_size > 15:
        node_font_size = 25 - int(max(x_set_size, y_set_size) / 2)
    else:
        node_font_size = 25
    node_font = pygame.font.Font(None, size=node_font_size)
    drone_font = pygame.font.Font(None, size=20)
    turn_font = pygame.font.Font(None, size=50)
    drone_img = pygame.image.load('assets/drone.svg')
    text_color = 'black'
    bg_color = 'white'
    turn_count = 0

    drone_actors = [DroneActor(text=str(d), tracker=d.turn_tracker)
                    for d in drones]
    for p in drone_actors:
        x, y = nodes[p.tracker[turn_count]].get_pos()
        p.set_pos(x, y)

    running = True
    while running:
        screen.fill(bg_color)

        # ===

        # Draw all the edges
        for e in edges:
            na = nodes[e.node_a]
            nb = nodes[e.node_b]
            draw_edge(screen, na.get_pos(), nb.get_pos(), text_color)

        # Draw all the nodes with their names and colors.
        for n in nodes:
            px = n.x
            py = n.y
            col = n.color
            radius = transform_radius(x_set_size, y_set_size)
            text_area = radius * 2 - 20
            if col == 'rainbow':
                draw_node(screen, px, py, 'red', radius)
                draw_node(screen, px, py, 'orange', int(radius * 0.8))
                draw_node(screen, px, py, 'yellow', int(radius * 0.6))
                draw_node(screen, px, py, 'green', int(radius * 0.4))
            else:
                draw_node(screen,  px, py, col, radius)
            if col == 'black':
                render_wrapped_text(screen, px, py, n.name, node_font,
                                    'white', text_area)
            else:
                render_wrapped_text(screen, px, py, n.name, node_font,
                                    text_color, text_area)

        # Draw all the drones and control their movement.
        for d in drone_actors:
            d.movement()
            draw_drone(screen, d, drone_font)

        prev_turn = turn_count
        no_movement = all(not d.moving for d in drone_actors)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    running = False
                if event.key == pygame.K_LEFT and no_movement:
                    if turn_count > 0:
                        turn_count -= 1
                if event.key == pygame.K_RIGHT and no_movement:
                    if turn_count < max_turns:
                        turn_count += 1

        if turn_count != prev_turn:
            print(f"Turn {turn_count}")
            for player in drone_actors:
                new_node = player.tracker[turn_count]
                if new_node == -1:
                    prev_node = player.tracker[turn_count - 1]
                    next_node = player.tracker[turn_count + 1]
                    prev_c = nodes[prev_node].get_pos()
                    next_c = nodes[next_node].get_pos()
                    new_pos = get_middle_point(next_c, prev_c)
                else:
                    new_pos = nodes[new_node].get_pos()
                print(f"{player.text}:  {new_node} {new_pos}")
                player.start_moving(new_pos)


        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()
