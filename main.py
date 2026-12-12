import asyncio

import pygame

from game import Game
from settings import FPS


async def main():
    pygame.init()

    try:
        pygame.mixer.init(
            frequency=44100,
            size=-16,
            channels=2,
            buffer=512
        )
    except pygame.error as error:
        print(f"Audio no disponible: {error}")

    game = Game()

    while game.running:
        dt = game.clock.tick(FPS) / 1000

        game.handle_events()

        if game.game_state == "menu":
            game.menu.update(dt)
            game.menu.draw()
            pygame.display.flip()
        else:
            game.update(dt)
            game.draw()

        await asyncio.sleep(0)

    game.audio.stop_music()
    pygame.quit()


asyncio.run(main())
