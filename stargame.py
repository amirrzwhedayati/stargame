import pygame
import random
pygame.init()
WIDTH = 900
HEIGHT = 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star Search")

BACKGROUND = (20, 25, 55)
PANEL = (35, 42, 80)
PINK = (245, 85, 170)
YELLOW = (255, 220, 60)
WHITE = (255, 255, 255)
GREEN = (70, 220, 130)
RED = (255, 90, 90)

font = pygame.font.SysFont("arial", 28, bold=True)
small_font = pygame.font.SysFont("arial", 22)
big_font = pygame.font.SysFont("arial", 48, bold=True)

clock = pygame.time.Clock()

GAME_TIME = 60
SHAPES = ["triangle", "square", "circle", "rectangle"]
correct = 0
wrong = 0
game_over = False

positions = []
for row in range(2):
    for col in range(5):
        x = 110 + col * 170
        y = 270 + row * 150
        positions.append((x, y))

def create_level():

    common_shape = random.choice(SHAPES)
    different_shape = random.choice(
        [s for s in SHAPES if s != common_shape]
    )
    objects = [common_shape] * 9 + [different_shape]
    random.shuffle(objects)
    target = objects.index(different_shape)
    return objects, target

def draw_shape(shape, x, y, color):
    size = 42
    if shape == "circle":
        pygame.draw.circle(screen, color, (x, y), size)
    elif shape == "square":
        rect = pygame.Rect(x - size, y - size, size * 2, size * 2)
        pygame.draw.rect(screen, color, rect, border_radius=5)
    elif shape == "rectangle":
        rect = pygame.Rect(x - 55, y - 32, 110, 64)
        pygame.draw.rect(screen, color, rect, border_radius=5)
    elif shape == "triangle":
        points = [
            (x, y - size),
            (x - size, y + size),
            (x + size, y + size)
        ]
        pygame.draw.polygon(screen, color, points)

def draw_text(text, font_style, color, x, y):
    surface = font_style.render(text, True, color)
    rect = surface.get_rect(center=(x, y))
    screen.blit(surface, rect)

def draw_game(objects, elapsed):
    screen.fill(BACKGROUND)
    pygame.draw.rect(
        screen, PANEL, (25, 20, WIDTH - 50, 100),
        border_radius=18
    )
    remaining = max(0, GAME_TIME - int(elapsed))

    draw_text(f"Time: {remaining}", font, WHITE, 150, 70)
    draw_text(f"Correct: {correct}", font, GREEN, 450, 70)
    draw_text(f"Wrong: {wrong}", font, RED, 720, 70)

    draw_text(
        "Find the different shape!",
        small_font, WHITE, WIDTH // 2, 165
    )

    pygame.draw.rect(
        screen, PANEL, (35, 195, WIDTH - 70, 390),
        border_radius=20
    )

    for i, shape in enumerate(objects):
        x, y = positions[i]
        draw_shape(shape, x, y, PINK)
    pygame.display.flip()

def draw_game_over():
    screen.fill(BACKGROUND)
    pygame.draw.rect(
        screen, PANEL, (150, 100, 600, 450),
        border_radius=25
    )

    draw_text("Game Over!", big_font, YELLOW, 450, 190)
    draw_text(f"Correct: {correct}", font, GREEN, 450, 280)
    draw_text(f"Wrong: {wrong}", font, RED, 450, 335)
    draw_text(
        "Press R to play again",
        small_font, WHITE, 450, 420
    )

    draw_text(
        "Press ESC to quit",
        small_font, WHITE, 450, 465
    )

    pygame.display.flip()

def reset_game():
    global correct, wrong, game_over
    global objects, target, start_ticks
    correct = 0
    wrong = 0
    game_over = False
    objects, target = create_level()
    start_ticks = pygame.time.get_ticks()

reset_game()
running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if game_over and event.key == pygame.K_r:
                reset_game()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and not game_over:
                elapsed = (pygame.time.get_ticks() - start_ticks) / 1000
                if elapsed < GAME_TIME:
                    mouse_x, mouse_y = event.pos
                    for i, (x, y) in enumerate(positions):

                        click_rect = pygame.Rect(
                            x - 60, y - 50, 120, 100
                        )
                        if click_rect.collidepoint(mouse_x, mouse_y):
                            if i == target:
                                correct += 1
                            else:
                                wrong += 1

                            objects, target = create_level()
                            break
                        
    elapsed = (pygame.time.get_ticks() - start_ticks) / 1000
    if not game_over:
        if elapsed >= GAME_TIME:
            game_over = True
            draw_game_over()
        else:
            draw_game(objects, elapsed)
    else:
        draw_game_over()
    clock.tick(60)

pygame.quit()