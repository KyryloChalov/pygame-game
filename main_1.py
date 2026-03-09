import pygame
from sys import exit

pygame.init()

# оголошуємо ширину і висоту екрана
width = 960
height = 740

# створюємо екран гри
screen = pygame.display.set_mode((width, height))

# встановлюємо кількість кадрів на секунду
fps = 60
# створюємо об'єкт таймера
clock = pygame.time.Clock()

# створюємо нову поверхню
# 1 — задаємо розміри:
width_ts = 200
height_ts = 200
# 2 — створюємо поверхню за розмірами
test_surface = pygame.Surface((width_ts, height_ts))
# 3 — додаємо колір
test_surface.fill("White")

# завантажуємо в змінну картинку з папки з нашим файлом
# back = pygame.image.load('unnamed-15-1-1536x909.png')
back = pygame.image.load("code_game_back.jpg")


# даємо назву вікну гри
pygame.display.set_caption("Kryyivka Game")

# оголошуємо змінну-прапор для циклу гри
game = True

# запускаємо нескінченний цикл
while game:
    # отримуємо список можливих дій гравця
    for event in pygame.event.get():
        # якщо користувач натиснув на хрестик закриття вікна…
        if event.type == pygame.QUIT:
            # …зупиняємо цикл
            pygame.quit()
            # додаємо коректне завершення роботи
            exit()

    # розміщуємо нову поверхню на нашому екрані — білий квадрат
    screen.blit(test_surface, (300, 100))

    # розміщуємо нову поверхню на нашому екрані — підготовлений jpeg
    screen.blit(back, (0, 0))

    # оновлюємо екран гри
    pygame.display.update()
    # додаємо до таймера кількість fps для частоти оновлення основного циклу
    clock.tick(fps)
