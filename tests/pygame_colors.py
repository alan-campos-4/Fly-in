from .color_all import find_all_colors
from src.game.draw import draw_edge
import pygame


def draw_color_line(surface: pygame.Surface, start, end, height, color: str):
    pygame.draw.line(surface, color, (start, height), (end, height), 15)
    return surface


class ColorTester():

    def __init__(self, colors, size, fps: int = 60, flags: int = 0) -> None:
        pygame.display.set_caption("Color Testers")
        self.color_list = colors
        self.surface = pygame.display.set_mode((800, len(colors) * 35), flags)
        self.rect = self.surface.get_rect()
        self.clock = pygame.time.Clock()
        self.delta = 0.0
        self.fps = fps
        self.font = pygame.font.Font(None, size=20)
        self.build_list()

    def main_loop(self) -> None:
        self.running = True
        while self.running:
            self.on_draw()
            for event in pygame.event.get():
                self.on_event(event)
            pygame.display.flip()
            self.delta = self.clock.tick(self.fps) * 0.001

    def on_event(self, event: pygame.Event) -> None:
        if event.type == pygame.QUIT:
            self.running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                self.running = False

    def on_draw(self) -> None:
        self.surface.fill('white')
        margin = 30
        sep = 30
        for y, col in enumerate(self.color_list):
            height = y * sep + margin
            height_l = height + 8
            line = self.font.render(col, True, 'black').convert_alpha()
            self.surface.blit(line, (margin, height))
            try:
                draw_color_line(self.surface, margin * 4, margin * 10, height_l, col)
            except ValueError:
                draw_color_line(self.surface, margin * 4, margin * 5, height_l, 'red')
                draw_color_line(self.surface, margin * 5, margin * 6, height_l, 'orange')
                draw_color_line(self.surface, margin * 6, margin * 7, height_l, 'yellow')
                draw_color_line(self.surface, margin * 7, margin * 8, height_l, 'green')
                draw_color_line(self.surface, margin * 8, margin * 9, height_l, 'blue')
                draw_color_line(self.surface, margin * 9, margin * 10, height_l, 'purple')


if __name__ == "__main__":
    colors = find_all_colors()
    colors.sort()

    pygame.init()
    ct = ColorTester(colors, (700, 500))
    ct.main_loop()
    pygame.quit()
    
