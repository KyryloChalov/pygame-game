import pygame
from sys import exit

# Константи гри
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 400
FPS = 60
HERO_SPEED = 20
OBJECT_SPEED = 4
COLLISION_LIMIT = 3

# Кольори
BROWN = "Brown"
WHITE = "White"
RED = "Red"


class GameObject:
    def __init__(self, image_path, start_x, start_y, reset_x):
        try:
            self.image = pygame.image.load(image_path).convert_alpha()
        except pygame.error as e:
            print(f"Помилка завантаження {image_path}: {e}")
            self.image = pygame.Surface((50, 50))
            self.image.fill(RED)
        self.rect = self.image.get_rect(center=(start_x, start_y))
        self.reset_x = reset_x
        self.active = False

    def update(self):
        if self.active:
            self.rect.left -= OBJECT_SPEED

    def reset(self):
        self.rect.left = self.reset_x
        self.active = False

    def activate(self):
        self.active = True


def load_assets():
    try:
        back = pygame.image.load("code_game_back_floor.jpg").convert()
        hero = pygame.image.load("detective.png").convert_alpha()
        pot = GameObject("teapot.png", 900, 345, 800)
        candle = GameObject("candlestick.png", 900, 70, 800)
        box = GameObject("wooden_box.png", 1000, 200, 1000)
        return back, hero, pot, candle, box
    except Exception as e:
        print(f"Помилка завантаження ресурсів: {e}")
        exit()


def init_game():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    pygame.display.set_caption("Detective CODE Game")

    # Шрифти
    try:
        text_font = pygame.font.Font("prstartk.ttf", 15)
        text_font_collide = pygame.font.Font("prstartk.ttf", 50)
    except:
        text_font = pygame.font.SysFont(None, 15)
        text_font_collide = pygame.font.SysFont(None, 50)

    text_surface = text_font.render("Detective CODE Game", False, WHITE)
    text_collide = text_font_collide.render("CoLLiDE!!", False, RED)
    text_game_over = text_font_collide.render("GAME OVER", False, RED)

    back, hero, pot, candle, box = load_assets()
    hero_rect = hero.get_rect(center=(75, 180))

    # Активуємо свічку для початку руху
    candle.active = True

    return (
        screen,
        clock,
        text_surface,
        text_collide,
        text_game_over,
        back,
        hero,
        hero_rect,
        pot,
        candle,
        box,
    )


def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()


def handle_input(hero_rect):
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        hero_rect.top -= HERO_SPEED
    if keys[pygame.K_DOWN]:
        hero_rect.top += HERO_SPEED


def update_objects(candle, pot, box):
    candle.update()
    if candle.rect.left <= 400 and not pot.active:
        pot.activate()
    pot.update()
    if pot.rect.left <= 400 and not box.active:
        box.activate()
    box.update()

    # Скидання позицій
    if candle.rect.right <= 0:
        candle.reset()
        candle.active = True  # Свічка залишається активною
    if pot.rect.right <= 0:
        pot.reset()
    if box.rect.right <= 0:
        box.reset()


def check_collisions(hero_rect, objects):
    return any(hero_rect.colliderect(obj.rect) for obj in objects if obj.active)


def draw(
    screen,
    back,
    hero,
    hero_rect,
    objects,
    text_surface,
    text_collide,
    collision_count,
    text_game_over,
):
    screen.blit(back, (0, 0))
    screen.blit(hero, hero_rect)
    for obj in objects:
        if obj.active:
            screen.blit(obj.image, obj.rect)
    back.blit(text_surface, (250, 15))

    if collision_count > 0 and collision_count < COLLISION_LIMIT:
        screen.blit(text_collide, (200, 165))
    elif collision_count >= COLLISION_LIMIT:
        screen.blit(text_game_over, (200, 165))


def main():
    (
        screen,
        clock,
        text_surface,
        text_collide,
        text_game_over,
        back,
        hero,
        hero_rect,
        pot,
        candle,
        box,
    ) = init_game()
    objects = [candle, pot, box]
    collision_count = 0
    previous_collided = False
    game = True

    while game:
        handle_events()
        handle_input(hero_rect)
        update_objects(candle, pot, box)
        collided = check_collisions(hero_rect, objects)
        if collided and not previous_collided:
            collision_count += 1
        previous_collided = collided

        if collision_count >= COLLISION_LIMIT:
            # Гра закінчується після 3 зіткнень
            game = False

        draw(
            screen,
            back,
            hero,
            hero_rect,
            objects,
            text_surface,
            text_collide,
            collision_count,
            text_game_over,
        )
        pygame.display.update()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
