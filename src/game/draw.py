import pygame
from typing import Any


def draw_edge(screen: pygame.Surface, a_x: int, a_y: int, b_x: int, b_y: int,
              color: str) -> Any:
    """Draw an line, representing an edge, across the screen.

    Args:
        a_x, a_y:   The coordinates of the start of the line.
        b_x, b_y:   The coordinates of the end of the line.
        color:      The color the line will have.
    """
    pygame.draw.line(screen, color, (a_x, a_y), (b_x, b_y), 6)
    return screen


def draw_node(screen: pygame.Surface, px: int, py: int, color: str,
              radius: int) -> Any:
    """Draw a circle, representing a node, in the screen.

    Args:
        px, py: The coordinates of the center of the circle.
        color:  The color the circle will have.
        radius: The radius of the circle.
    """
    pygame.draw.circle(screen, color, (px, py), radius)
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

"""
    for line in text_lines:
        # Get the leftmost space ignoring leading whitespace
        start = len(line) - len(line.lstrip())
        start = line.index(' ', start)
        while start + 1 < len(line):
            # Get the next potential splitting point
            next = line.index(' ', start + 1)
            if font.size(line[:next])[0] <= width:
                start = next
            else:
                wrapped_lines.append(line[:start])
                line = line[start+1:]
                start = line.index(' ')
        line = line[:-1]
        if line:
            wrapped_lines.append(line)
    return wrapped_lines
"""

def render_wrapped_text(screen: pygame.Surface, px: int, py: int,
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
    start = py - int(text_space / 2)

    for y, line in enumerate(rendered):
        line_rect = line.get_rect()
        line_rect.center = (px, start + y * line_height)
        screen.blit(line, line_rect)

    return screen
