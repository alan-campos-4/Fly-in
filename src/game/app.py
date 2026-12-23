import pygame
from .draw import draw_edge, draw_node, render_wrapped_text
from .transform import get_node_positions, transform_radius, adjust_values, get_middle_point
from .parameters import Parameters
from src.models import Graph, Drone

def launch_game(g: Graph, drones: list[Drone], max_turns: int) -> None:
    """Launch the game."""

    nodes = g.nodes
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
    turn_font = pygame.font.Font(None, size=50)
    drone_img = pygame.image.load('assets/drone.svg')
    text_color = 'black'
    bg_color = 'white'
    turn_count = 0

    running = True
    while running:
        screen.fill(bg_color)

        for e in g.edges:
            na = nodes[e.node_a]
            nb = nodes[e.node_b]
            draw_edge(screen, na.get_pos(), nb.get_pos(), text_color)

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

        for d in drones:
            current_pos = d.turn_tracker[turn_count]
            if current_pos == -1:
                prev_pos = d.turn_tracker[turn_count - 1]
                next_pos = d.turn_tracker[turn_count + 1]
                prev_c = nodes[prev_pos].get_pos()
                next_c = nodes[next_pos].get_pos()
                print(prev_pos, "...", next_pos)
                x, y = get_middle_point(next_c, prev_c)
            else:
                x, y = nodes[current_pos].get_pos()
            print(d, x, y)

            drone_text = node_font.render(f"{d}", True, 'white')
            drone_text_r = drone_text.get_rect()
            drone_img_r = drone_img.get_rect()
            drone_text_r.center = (x, y)
            drone_img_r.center = (x, y)
            screen.blit(drone_img, drone_img_r)
            screen.blit(drone_text, drone_text_r)

        turn_text = turn_font.render(f"Turn {turn_count}", True, text_color)
        screen.blit(turn_text, (10, 10))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Modify the turn counter when -> or <- is pressed.
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    if turn_count < max_turns:
                        turn_count += 1
                if event.key == pygame.K_LEFT:
                    if turn_count > 0:
                        turn_count -= 1
                if event.key == pygame.K_q:
                    running = False

        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()
