import pygame
import os

pygame.init()

WIDTH = 1200
HEIGHT = 750

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Барабашка")
clock = pygame.time.Clock()

title_font = pygame.font.SysFont("georgia", 65, bold=True)
button_font = pygame.font.SysFont("georgia", 32, bold=True)
small_font = pygame.font.SysFont("georgia", 24, bold=True)
rules_font = pygame.font.SysFont("georgia", 23)

folder = os.path.dirname(__file__)

bg_image = pygame.image.load(os.path.join(folder, "Barabashka.png"))
bg_image = pygame.transform.scale(bg_image, (WIDTH, HEIGHT))

rules_image = pygame.image.load(os.path.join(folder, "Rules.png"))
rules_image = pygame.transform.scale(rules_image, (WIDTH, HEIGHT))

play_button = pygame.Rect(450, 350, 300, 70)
rules_button = pygame.Rect(450, 450, 300, 70)
close_button = pygame.Rect(1030, 22, 150, 46)

rules_panel = pygame.Rect(180, 65, 840, 620)

rules_text = [
    "1. ПОДГОТОВКА",
    "Играют два человека. На столе 5 предметов",
    "разных цветов. Карточки появляются на экране.",
    "",
    "2. КАК ИГРАТЬ",
    "Оба игрока поднимают руки. После появления",
    "карточки нужно первым схватить правильный предмет.",
    "",
    "3. КАК НАЙТИ ПРАВИЛЬНЫЙ ПРЕДМЕТ?",
    "Если предмет изображён в своём цвете — бери его!",
    "Если оба не своих цветов — бери предмет, которого",
    "нет на карточке и цвет которого не указан.",
    "",
    "4. ОЧКИ И ПОБЕДА",
    "Правильный ответ — 1 очко.",
    "Ошибка — 1 очко сопернику.",
    "После раунда предметы возвращаются на стол.",
    "Побеждает тот, кто первым наберёт 10 очков!"
]


def draw_button(rect, text, font=button_font):
    mouse_pos = pygame.mouse.get_pos()

    if rect.collidepoint(mouse_pos):
        color = (150, 90, 200)
    else:
        color = (90, 50, 140)

    pygame.draw.rect(screen, color, rect, border_radius=18)

    label = font.render(text, True, "white")
    screen.blit(label, label.get_rect(center=rect.center))


def draw_main_menu():
    title = title_font.render("БАРАБАШКА", True, "white")
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 230)))

    draw_button(play_button, "ИГРАТЬ")
    draw_button(rules_button, "ПРАВИЛА")


def draw_rules():
    screen.blit(rules_image, (0, 0))

    panel = pygame.Surface(rules_panel.size, pygame.SRCALPHA)
    panel.fill((35, 25, 65, 150))
    screen.blit(panel, rules_panel.topleft)

    pygame.draw.rect(screen, (180, 120, 230), rules_panel, 4, border_radius=25)

    title = title_font.render("ПРАВИЛА ИГРЫ", True, "white")
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 120)))

    y = 175
    for line in rules_text:
        if line[:1].isdigit():
            color = (220, 180, 255)
        else:
            color = "white"

        text = rules_font.render(line, True, color)
        screen.blit(text, (225, y))
        y += 27

    draw_button(close_button, "ЗАКРЫТЬ", small_font)


def draw_game():
    title = title_font.render("ИГРА!", True, "white")
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 350)))


show_rules = False
playing = False
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if show_rules:
                if close_button.collidepoint(event.pos):
                    show_rules = False
            elif not playing:
                if play_button.collidepoint(event.pos):
                    playing = True

                if rules_button.collidepoint(event.pos):
                    show_rules = True

    screen.blit(bg_image, (0, 0))

    if playing:
        draw_game()
    elif show_rules:
        draw_rules()
    else:
        draw_main_menu()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()