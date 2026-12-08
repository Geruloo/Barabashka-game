import pygame

pygame.init()

WIDTH = 1200
HEIGHT = 750

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Барабашка")
clock = pygame.time.Clock()

title_font = pygame.font.SysFont("monotypecorsiva", 100)
button_font = pygame.font.SysFont("segoeprint", 32, bold=True)
small_font = pygame.font.SysFont("segoeprint", 22, bold=True)
rules_font = pygame.font.SysFont("constantia", 24)

GOLD = (255, 200, 90)
CREAM = (255, 238, 200)
WOOD = (75, 42, 20)
LIGHT_WOOD = (125, 75, 35)
SHADOW = (30, 15, 5)

bg_image = pygame.image.load("Lobby.png")
bg_image = pygame.transform.scale(bg_image, (WIDTH, HEIGHT))

rules_image = pygame.image.load("Rules.png")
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
        color = LIGHT_WOOD
    else:
        color = WOOD

    pygame.draw.rect(screen, color, rect, border_radius=18)
    pygame.draw.rect(screen, GOLD, rect, 3, border_radius=18)

    label = font.render(text, True, CREAM)
    screen.blit(label, label.get_rect(center=rect.center))


def draw_title(text, y):
    shadow = title_font.render(text, True, SHADOW)
    screen.blit(shadow, shadow.get_rect(center=(WIDTH // 2 + 4, y + 4)))
    title = title_font.render(text, True, GOLD)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, y)))


def draw_main_menu():
    draw_title("БАРАБАШКА", 230)

    draw_button(play_button, "ИГРАТЬ")
    draw_button(rules_button, "ПРАВИЛА")


def draw_rules():
    screen.blit(rules_image, (0, 0))

    panel = pygame.Surface(rules_panel.size, pygame.SRCALPHA)
    panel.fill((35, 20, 10, 200))
    screen.blit(panel, rules_panel.topleft)

    pygame.draw.rect(screen, GOLD, rules_panel, 4, border_radius=25)

    draw_title("ПРАВИЛА ИГРЫ", 120)

    y = 175
    for line in rules_text:
        if line[:1].isdigit():
            color = GOLD
        else:
            color = CREAM

        text = rules_font.render(line, True, color)
        screen.blit(text, (225, y))
        y += 27

    draw_button(close_button, "ЗАКРЫТЬ", small_font)

def lobby():
    show_rules = False
    playing = False
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if show_rules:
                    if close_button.collidepoint(event.pos):
                        show_rules = False
                elif not playing:
                    if play_button.collidepoint(event.pos):
                        running = False

                    if rules_button.collidepoint(event.pos):
                        show_rules = True

        screen.blit(bg_image, (0, 0))

        if show_rules:
            draw_rules()
        else:
            draw_main_menu()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()