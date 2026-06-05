import pygame

from animations import load_asset
from player import Player
from scenario import Scenario


def main():
    """Main game loop."""
    pygame.init()
    pygame.display.set_caption("Echos of the Soul")
    clock = pygame.time.Clock()
    fps = 60
    scale = 3  # Scale factor for larger window

    # Create scenario
    scenario = Scenario(scale)
    screen_width, screen_height = scenario.get_size()
    
    # Create screen with scenario dimensions
    screen = pygame.display.set_mode((screen_width, screen_height))
    
    # Create player
    player = Player(screen_width // 2, screen_height - 80, screen_width, screen_height, scale, scenario.get_mask())

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    player.jump()

        keys = pygame.key.get_pressed()
        dt = clock.tick(fps)
        player.update(dt, keys, screen_width, screen_height)

        screen.fill((0, 0, 0))
        scenario.draw(screen)
        screen.blit(player.image, player.rect)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
