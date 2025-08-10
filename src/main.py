import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, PATH_BG, PATH_PLAYER, PATH_GUARD, GROUND_Y, PATH_WALK
from entities.background import Background
from entities.player import Player

def main():
    # Init
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("My Game")
    clock = pygame.time.Clock()

    # Load background
    bg = Background(PATH_BG)

    # Load player and set position
    player = Player(PATH_PLAYER, PATH_WALK, PATH_GUARD, height = 75)
    # player.height = 75
    player.x = 50
    player.y = GROUND_Y - player.height

    # Main loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_j:
                    player.jump()

        # Read keys
        keys = pygame.key.get_pressed()

        # Handle guard stance
        if keys[pygame.K_g]:
            player.guard()
            player.state = 'guard'  # Force the state
        elif player.state == 'guard':  # Only reset if we were guarding
            player.state = 'idle'

        # Only allow movement if not guarding
        dx = 0
        if player.state != 'guard':
            if keys[pygame.K_RIGHT]:
                dx += player.speed
            if keys[pygame.K_LEFT]:
                dx -= player.speed

        # Move the player
        player.move(dx, 0)
        # keep player on screen horizontally
        player.x = max(0, min(player.x, SCREEN_WIDTH - player.width))
        # keep player on screen vertically
        player.y = max(0, min(player.y, SCREEN_HEIGHT - player.height))
        
        player.update()
        # Draw
        bg.draw(screen)
        img =player.get_image()
        screen.blit(img, (player.x, player.y))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
