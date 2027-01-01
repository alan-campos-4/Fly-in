import pygame
from typing import Any
from .actors import DroneActor


def draw_edge(screen: pygame.Surface, a: tuple[int, int], b: tuple[int, int],
              color: str) -> Any:
    """Draw an line, representing an edge, across the screen.

    Args:
        a:      The coordinates of the start of the line.
        b:      The coordinates of the end of the line.
        color:  The color the line will have.
    """
    pygame.draw.line(screen, color, (a[0], a[1]), (b[0], b[1]), 6)
    return screen


def draw_node(screen: pygame.Surface, pos: tuple[int, int], color: str,
              radius: int) -> Any:
    """Draw a circle, representing a node, in the screen.

    Args:
        px, py: The coordinates of the center of the circle.
        color:  The color the circle will have.
        radius: The radius of the circle.
    """
    pygame.draw.circle(screen, color, pos, radius)
    return screen


def draw_drone(screen: pygame.Surface, d: DroneActor,
               font: pygame.Font) -> Any:
    """Draw a drone actor in the screen.

    Args:
        d:      The drone to draw.
        font:   The font the drone name will be rendered in.
    """
    text = font.render(d.name, True, 'white').convert_alpha()
    text_rect = text.get_rect()
    text_rect.center = d.rect.center
    screen.blit(d.image, d.rect)
    screen.blit(text, text_rect)
    return screen


def render_text(screen: pygame.Surface, pos: tuple[int, int], text: str,
                font: pygame.Font, color: str) -> Any:
    """."""
    rtext = font.render(text, True, color).convert_alpha()
    screen.blit(rtext, pos)
    return screen


def wrap_text(text: str, font: pygame.Font, width: int) -> list[str]:
    """Wrap text to fit inside a given width when rendered.

    Args:
        text:	The text to be wrapped.
        font:	The font the text will be rendered in.
        width:  The width to wrap to.

    Returns:
        a list of the text divided into lines.
    """
    wrapped_lines = []
    line = ''.join(text)

    if '_' in line:
        ind = line.index('_')
        fw = font.size(line)[0]
        if fw > width:
            wrapped_lines.append(line[:ind])
            line = line[ind:]

    start = 0
    while start < len(line):
        fw = font.size(line[:start])[0]
        if fw > width:
            wrapped_lines.append(line[:start])
            line = line[start:]
            start = 0
        else:
            start += 1
    wrapped_lines.append(line)
    if not wrapped_lines:
        return [text]
    return wrapped_lines


def render_wrapped_text(screen: pygame.Surface, pos: tuple[int, int],
                        text: str, font: pygame.Font, color: str,
                        width: int) -> Any:
    """Draw the given text in the given font centered in the position.

    Args:
        px, py: The coordinates where the text will be centered around.
        text:	The text to render.
        font:	The font to render in.
        color:	The color to render the font in, default is white.
        width:  The maximum width one line can have.
    """
    lines = wrap_text(text, font, width)
    rendered = [font.render(line, True, color).convert_alpha()
                for line in lines]

    line_height = font.get_linesize()
    text_space = line_height * (len(lines) - 1)
    start = pos[1] - int(text_space / 2)

    px = pos[0]
    for y, line in enumerate(rendered):
        line_rect = line.get_rect()
        line_rect.center = (px, start + y * line_height)
        screen.blit(line, line_rect)

    return screen
