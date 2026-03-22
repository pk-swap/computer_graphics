import pygame
import sys
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Tower Stack Game - Colored Blocks with Background")

# Load background image
bg = pygame.image.load("sunny-green-hills-with-dry-tree-branches-and-spring-flower-plants-vector.png")
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

# Block colors
COLORS = [
    (200, 0, 0),    # red
    (0, 200, 0),    # green
    (0, 0, 200),    # blue
    (200, 200, 0),  # yellow
    (200, 0, 200),  # magenta
]

# Block size
BLOCK_WIDTH = 150
BLOCK_HEIGHT = 40

font = pygame.font.SysFont(None, 32) #fonttype,size in pixel
clock = pygame.time.Clock() #speed of game loop

# Levels
def level_settings(level):
    if level == "easy":
        return 2, 5   # speed, fall_speed of block
    elif level == "medium":
        return 4, 7
    else:
        return 6, 9 #hard

level = None
speed = 0
fall_speed = 0

stack = [] #hold all the blocks that have already been placed successfully in the tower.
current_block = None #-  block currently moving left-right or falling.
direction = 1 # left/right movement.
falling = False # whether the block is dropping.
score = 0 # how many blocks have been successfully stacked.
game_over = False 

while True:
    clock.tick(60)#limits the loop to 60fps ,runs untile quit

    # Draw background image
    screen.blit(bg, (0, 0))#refreshes the background every frame before drawing blocks and text.

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Calls Level selection
        if level is None and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                level = "easy"
            elif event.key == pygame.K_2:
                level = "medium"
            elif event.key == pygame.K_3:
                level = "hard"

            if level:
                speed, fall_speed = level_settings(level)

                # Base block at bottom center
                base = pygame.Rect(
                    (WIDTH - BLOCK_WIDTH) // 2,
                    HEIGHT - BLOCK_HEIGHT,
                    BLOCK_WIDTH,
                    BLOCK_HEIGHT
                )
                stack = [base]

                # First moving block
                current_block = pygame.Rect(
                    random.randint(0, WIDTH - BLOCK_WIDTH),
                    0,
                    BLOCK_WIDTH,
                    BLOCK_HEIGHT
                )

        elif not game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not falling: # press space to drop block
                falling = True

    # Move block left-right
    if level and not falling and not game_over:
        current_block.x += speed * direction
        if current_block.left <= 0 or current_block.right >= WIDTH:
            direction *= -1

    # Falling motion moves block down and check top block collision
    if falling and not game_over:
        current_block.y += fall_speed
        top_block = stack[-1]

        if current_block.bottom >= top_block.top:
            overlap = min(current_block.right, top_block.right) - max(current_block.left, top_block.left)

            if overlap <= 5:#if overlapping very small endgame
                game_over = True
            else:#adjust block size,add blocks to stack and increase score
                current_block.width = overlap
                current_block.left = max(current_block.left, top_block.left)
                current_block.bottom = top_block.top
                stack.append(current_block)
                score += 1

                # Spawn next block at top
                current_block = pygame.Rect(
                    random.randint(0, WIDTH - overlap),
                    0,
                    overlap,
                    BLOCK_HEIGHT
                )
                direction = random.choice([-1, 1])
                falling = False

    # Draw stacked blocks with different colors
    for i, block in enumerate(stack):
        color = COLORS[i % len(COLORS)]  # cycle through colors
        pygame.draw.rect(screen, color, block)

    # Draw current moving block
    if level and not game_over:
        color = COLORS[len(stack) % len(COLORS)]
        pygame.draw.rect(screen, color, current_block)

    # first page before game starts showing level and all
    if level is None:
        screen.blit(font.render("Press 1 : Easy", True, (0, 0, 0)), (120, 220))
        screen.blit(font.render("Press 2 : Medium", True, (0, 0, 0)), (120, 260))
        screen.blit(font.render("Press 3 : Hard", True, (0, 0, 0)), (120, 300))
    else:
        screen.blit(font.render(f"Level: {level.capitalize()}", True, (0, 0, 0)), (10, 10))
        screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (10, 40))

    if game_over:#game over message
        screen.blit(font.render("GAME OVER", True, (255, 0, 0)), (130, 300))

    pygame.display.update()#refreshes screen every frame
