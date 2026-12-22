import pygame
from src import Graph


def transform_positions(p_values: list[int],
                        p_space: int, p_center: int) -> list[int]:
    """Transform the position values for nodes to match the size of
    a dimension (x or y), i.e.: to distribute them across the screen.

    Args:
        p_values:	the original position values.
        p_space:	the size of the dimension.
        p_center:	the center of the dimension.

    Returns:
        the new positions to match the size of the dimension,
            with margins applied.

    0 1 2 3		300

    150 250 350 450

    150+0*100 150+1*100 150+2*100
    """
    while not all(p >= 0 for p in p_values):
        p_val_temp = [p + 1 for p in p_values]
        p_values = p_val_temp
    size = len(set(p_values)) - 1
    if size > 0:
        separate = 150
        space = separate * size
        while space > p_space:
            separate -= 20
            space = separate * size
        start = int(p_center - (space / 2))
        return [start + v * separate for v in p_values]
    else:
        return [p_center for _ in range(len(p_values))]


def launch_game(g: Graph) -> None:
    """Launch the game."""

    x_values = [n.x for n in g.nodes]
    y_values = [n.y for n in g.nodes]

    x_space = 1500
    y_space = 1000

    x_center = int(x_space / 2)
    y_center = int(y_space / 2)

    x_values_grid = transform_positions(x_values, x_space, x_center)
    y_values_grid = transform_positions(y_values, y_space, y_center)

    for i in range(len(g.nodes)):
        g.nodes[i].x = x_values_grid[i]
        g.nodes[i].y = y_values_grid[i]

    pygame.init()
    screen = pygame.display.set_mode((x_space, y_space))
    clock = pygame.time.Clock()

    delta_time = 0.1

    font = pygame.font.Font(None, size=25)
    radius = 50
    color_black = (0, 0, 0)
    color_white = (255, 255, 255)

    moving = False
    x = 0.0

    running = True
    while running:
        screen.fill(color_white)

        for e in g.edges:
            n_a = g.nodes[e.node_a]
            n_b = g.nodes[e.node_b]
            pygame.draw.line(screen, color_black,
                             (n_a.x, n_a.y), (n_b.x, n_b.y), 6)

        for n in g.nodes:
            pos_x = n.x
            pos_y = n.y
            pygame.draw.circle(screen, n.color, (pos_x, pos_y), radius)
            text = font.render(n.name, True, color_black)
            text_rect = text.get_rect()
            text_rect.center = (pos_x, pos_y)
            screen.blit(text, text_rect)

        if moving:
            x += 50 * delta_time

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_d:
                    moving = True
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_d:
                    moving = False

        pygame.display.flip()

        delta_time = clock.tick(60) / 1000
        delta_time = max(0.001, min(0.1, delta_time))

    pygame.quit()
