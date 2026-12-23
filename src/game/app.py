import pygame
from .draw import draw_edge, draw_node, render_wrapped_text
from .transform import transform_positions, transform_radius, adjust_values
from src import Graph, Drone


def launch_game(g: Graph, drones: list[Drone], max_turns: int) -> None:
    """Launch the game."""

    x_size = 1500
    y_size = 900

    nodes = g.nodes
    adjust_values(nodes)
    n_drones = len(drones)


    x_set_size = max([n.x for n in nodes]) + 1
    y_set_size = max([n.y for n in nodes]) + 1

    x_center = int(x_size / 2)
    y_center = int(y_size / 2)

    x_eq_points = transform_positions(x_size, x_center, x_set_size)
    y_eq_points = transform_positions(y_size, y_center, y_set_size)

    for n in nodes:
        n.x = int(x_eq_points[n.x])
        n.y = int(y_eq_points[n.y])

    pygame.init()
    screen = pygame.display.set_mode((x_size, y_size))
    clock = pygame.time.Clock()

    if x_set_size > 15 or y_set_size > 15:
        node_font_size = 25 - int(max(x_set_size, y_set_size) / 2)
    else:
        node_font_size = 25
    node_font = pygame.font.Font(None, size=node_font_size)
    turn_font = pygame.font.Font(None, size=50)
    text_color = 'black'
    bg_color = 'white'

    turn_count = 0

    running = True
    while running:
        screen.fill(bg_color)

        for e in g.edges:
            node_a = nodes[e.node_a]
            node_b = nodes[e.node_b]
            draw_edge(screen, node_a.x, node_a.y, node_b.x, node_b.y,
                      text_color)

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

        turn_info = ""
        for d in drones:
            current_pos = d.turn_tracker[turn_count]
            turn_info += f"{d}-{nodes[current_pos].name} "
        turn_text = turn_font.render(f"Turn {turn_count}", True, text_color)
        turn_text1 = node_font.render(f"{turn_info}", True, text_color)
        screen.blit(turn_text, (10, 10))
        screen.blit(turn_text1, (10, 30))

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

        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()
