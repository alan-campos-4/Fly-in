import pygame

from pydantic import BaseModel, Field, model_validator, ConfigDict
from typing import Any
from typing_extensions import Self


class DroneSprite(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    image: pygame.Surface = pygame.image.load('assets/drone.svg')
    rect: Any = Field(default=None)
    text: str
    speed: int = Field(default=2)
    tracker: list[int]
    moving: bool = False
    destination: tuple[int, int] = (0, 0)

    @model_validator(mode='after')
    def check_model(self) -> Self:
        self.rect = self.image.get_rect()
        return self

    def start_moving(self, new_pos) -> None:
        self.moving = True
        self.destination = new_pos

    def movement(self) -> None:
        if self.moving:
            x, y = self.rect.center
            dest_x, dest_y = self.destination
            if dest_x != x or dest_y != y:
                if dest_x > x:
                    x += self.speed
                elif dest_x < x:
                    x -= self.speed
                if dest_y > y:
                    y += self.speed
                elif dest_y < y:
                    y -= self.speed
            self.rect.center = (x, y)
            if x == dest_x and y == dest_y:
                self.moving = False


def blit_player(screen: pygame.Surface, d: DroneSprite) -> Any:
    screen.blit(player.image, player.rect)
    return screen

    """
    pos = node_pos[player.tracker[turn_count]]
        textt = font.render(player.text, True, 'white')
        textt_r = textt.get_rect()
        textt_r.center = pos
        player.rect.center = pos
        screen.blit(player.image, player.rect)
        screen.blit(textt, player.rect)
    """


if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((700, 700), pygame.RESIZABLE)
    clock = pygame.time.Clock()

    node_pos = [(350, 150), (150, 350), (350, 350), (500, 350)]
    turn_count = 0
    max_turns = len(node_pos) - 1

    player1 = DroneSprite(text="D1", tracker=[0, 1, 2, 3])
    player2 = DroneSprite(text="D2", tracker=[0, 0, 1, 2])
    player_list = [player1, player2]
    for p in player_list:
        p.rect.center = node_pos[p.tracker[turn_count]]

    # screen.blit(player.image, player.rect)
    font = pygame.font.Font(None, size=50)
    # pygame.display.update()

    running = True

    print(f"Turn {turn_count}")
    for player in player_list:
        node = player.tracker[turn_count]
        pos = node_pos[node]
        print(f"{player.text}:  {node} {pos}")

    while running:

        clock.tick(60)
        screen.fill((255,255,255))

        for player in player_list:
            player.movement()
            blit_player(screen, player)

        pygame.display.update()

        prev_turn = turn_count
        no_movement = all(not d.moving for d in player_list)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    running = False
                if event.key == pygame.K_LEFT:
                    if no_movement:
                        if turn_count > 0:
                            turn_count -= 1
                if event.key == pygame.K_RIGHT:
                    if no_movement:
                        if turn_count < max_turns:
                            turn_count += 1
        
        if turn_count != prev_turn:
            print(f"Turn {turn_count}")
            for player in player_list:
                new_node = player.tracker[turn_count]
                new_pos = node_pos[new_node]
                print(f"{player.text}:  {node} {pos}")
                player.start_moving(new_pos)

    pygame.quit()
