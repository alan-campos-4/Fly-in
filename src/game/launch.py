import pygame
from src.models import Graph, Drone
from .actors import DroneActor
from .transform import adjust_values
from .window import Window


def launch_game(g: Graph, drones: list[Drone], max_turns: int) -> None:
    """Launch the game."""

    adjust_values(g.nodes)
    drone_actors = [DroneActor(name=str(d), tracker=d.turn_tracker)
                    for d in drones]
    pygame.init()
    window = Window("Fly-in", (1500, 900), g.nodes, g.edges,
                    drone_actors, max_turns)
    window.main_loop()
    pygame.quit()
