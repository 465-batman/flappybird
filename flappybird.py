import pygame
import random
import time


music = True
collision = False
pipe_collision = True
sphere_active = True
pause_start_time = 0
pause_duration = 11000
score_sphere = random.randint(5,70)

# Définition des couleurs
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)

# Paramètres de l'écran
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 1000
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")

tableau_scores = [["XXXX", "0"],
                  ["XXXX", "0"],
                  ["XXXX", "0"],
                  ["XXXX", "0"],
                  ["XXXX", "0"]]

#parametres de l'oiseau
bird_size = 30
bird_x = 100
bird_y = 300
bird_drop_speed = 0
bird_jump = -10

#importation des images des oiseaux
image_bird = ["bird0.png", "bird1.png", "bird2.png", "bird3.png", "bird4.png", "bird5.png"]
bird0 = pygame.image.load(image_bird[0])
bird0 = pygame.transform.scale(bird0, (150,150))
bird1 = pygame.image.load(image_bird[1])
bird1 = pygame.transform.scale(bird1, (150, 150))
bird2 = pygame.image.load(image_bird[2])
bird2 = pygame.transform.scale(bird2, (150, 150))
bird3 = pygame.image.load(image_bird[3])
bird3 = pygame.transform.scale(bird3, (150, 150))
bird4 = pygame.image.load(image_bird[4])
bird4 = pygame.transform.scale(bird4, (150, 150))
bird5 = pygame.image.load(image_bird[5])
bird5 = pygame.transform.scale(bird5, (150, 150))
list_bird = [bird0, bird1, bird2, bird3, bird4, bird5]
position_oiseau = (SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT // 2 + 10)
image_choisie = 0
selected_bird = list_bird[image_choisie]
bird_rect = selected_bird.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))


# Paramètres des tuyaux
pipe_width = 50
pipe_gap = 200
pipe_x = SCREEN_WIDTH
pipe_speed = 5
pipe_height = [random.randint(200, 800) for _ in range(2)]
pipe_passed = False
score = 0
fichier_musique = "Pacman_Remix.mp3"

def afficher_tableau_scores(scores):
    SCREEN.fill(WHITE)
    lines = []
    lines.append("Appuyer sur A pour revenir au menu ")
    text = [font.render(line, True, BLACK) for line in lines]
    text_rect = text[0].get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 200))
    SCREEN.blit(text[0], text_rect)
    y = 50
    texte = "TABLEAU DES SCORES :"
    text = font.render(texte, True, BLACK)
    text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y))
    SCREEN.blit(text, text_rect)
    y += 80

    for i, (nom_joueur, score) in enumerate(scores, start=0):
        texte = f"{i + 1}. {nom_joueur} - {score}"
        text = font.render(texte, True, BLACK)
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y))
        SCREEN.blit(text, text_rect)
        y += 60
    pygame.display.flip()

def update_scores():
    position = 5
    for i in range(5):
        if score > int(tableau_scores[i][1]):
            position = i
            break

    if position == 4:
        tableau_scores[4][0] = pseudo
        tableau_scores[4][1] = score
    elif position == 3:
        tableau_scores[4][0] = tableau_scores[3][0]
        tableau_scores[4][1] = tableau_scores[3][1]
        tableau_scores[3][0] = pseudo
        tableau_scores[3][1] = score
    elif position == 2:
        tableau_scores[4][0] = tableau_scores[3][0]
        tableau_scores[4][1] = tableau_scores[3][1]
        tableau_scores[3][0] = tableau_scores[2][0]
        tableau_scores[3][1] = tableau_scores[2][1]
        tableau_scores[2][0] = pseudo
        tableau_scores[2][1] = score
    elif position == 1:
        tableau_scores[4][0] = tableau_scores[3][0]
        tableau_scores[4][1] = tableau_scores[3][1]
        tableau_scores[3][0] = tableau_scores[2][0]
        tableau_scores[3][1] = tableau_scores[2][1]
        tableau_scores[2][0] = tableau_scores[1][0]
        tableau_scores[2][1] = tableau_scores[1][1]
        tableau_scores[1][0] = pseudo
        tableau_scores[1][1] = score
    elif position == 0:
        tableau_scores[4][0] = tableau_scores[3][0]
        tableau_scores[4][1] = tableau_scores[3][1]
        tableau_scores[3][0] = tableau_scores[2][0]
        tableau_scores[3][1] = tableau_scores[2][1]
        tableau_scores[2][0] = tableau_scores[1][0]
        tableau_scores[2][1] = tableau_scores[1][1]
        tableau_scores[1][0] = tableau_scores[0][0]
        tableau_scores[1][1] = tableau_scores[0][1]
        tableau_scores[0][0] = pseudo
        tableau_scores[0][1] = score

def charger_fichier_score():
    with open('fond_4.png', 'r') as fichier:
        for i, ligne in enumerate(fichier, start=0):
            nom_joueur , score_joueur = ligne.strip().split(" ")
            tableau_scores[i] = [nom_joueur, str(score_joueur)]

def enregistrer_scores():
    text_score = ""
    with open('fond_4.png', 'w') as fichier:
        for i, ligne in enumerate(tableau_scores, start=0):
            if i == 0:
                text_score = str(ligne[0]) + " " + str(ligne[1])
            if not (i == 0):
                text_score = text_score + "\n" + str(ligne[0]) + " " + str(ligne[1])
        fichier.write(text_score)

def afficher_menu():
    if image_choisie == 0:
        SCREEN.blit(list_bird[0], position_oiseau)
    elif image_choisie == 1:
        SCREEN.blit(list_bird[1], position_oiseau)
    elif image_choisie == 2:
        SCREEN.blit(list_bird[2], position_oiseau)
    elif image_choisie == 3:
        SCREEN.blit(list_bird[3], position_oiseau)
    elif image_choisie == 4:
        SCREEN.blit(list_bird[4], position_oiseau)
    elif image_choisie == 5:
        SCREEN.blit(list_bird[5], position_oiseau)
    pygame.display.flip()

def init_parameter():
    global bird_size
    bird_size = 30
    global bird_x
    bird_x = 100
    global bird_y
    bird_y = 300
    global bird_drop_speed
    bird_drop_speed = 0
    global bird_jump
    bird_jump = -10

    # Paramètres des tuyaux
    global pipe_width
    pipe_width = 50
    global pipe_gap
    pipe_gap = 200
    global pipe_x
    pipe_x = SCREEN_WIDTH
    global pipe_speed
    pipe_speed = 5
    global pipe_height
    pipe_height = [random.randint(200, 800) for _ in range(2)]
    global pipe_passed
    pipe_passed = False
    global score
    score = 0

def print_parameter():
    print(">>> PRINT PARAM <<<")
    print("bird_size: " + str(bird_size))
    print("bird_x: " + str(bird_x))
    print("bird_y: " + str(bird_y))
    print("bird_drop_speed: " + str(bird_drop_speed))
    print("bird_jump: " + str(bird_jump))
    print("pipe_width: " + str(pipe_width))
    print("pipe_gap: " + str(pipe_gap))
    print("pipe_x: " + str(pipe_x))
    print("pipe_speed: " + str(pipe_speed))
    print("pipe_height: " + str(pipe_height))
    print("pipe_passed: " +str(pipe_passed))
    print("score: " + str(score))


def pop_up_get_ready ():
    SCREEN.fill(WHITE)
    display_font("Get Ready !")
    time.sleep(1)
    SCREEN.fill(WHITE)
    display_font("3")
    time.sleep(1)
    SCREEN.fill(WHITE)
    display_font("2")
    time.sleep(1)
    SCREEN.fill(WHITE)
    display_font("1")
    time.sleep(1)
def display_font (monTexte):
    font = pygame.font.Font(None, 36)
    text = font.render(monTexte, True, BLACK)
    text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    SCREEN.blit(text, text_rect)
    pygame.display.flip()

def draw_textmenu(text, font, color, x, y):
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.center = (x, y)
    SCREEN.blit(text_surface, text_rect)
def pop_up_fin ():
    SCREEN.fill(BLACK)
    SCREEN.blit(image_game_over,image_rect_gameover)
    font = pygame.font.Font(None, 70)
    lines = []
    lines.append("Score : " + str(score))
    text = [font.render(line, True, RED) for line in lines]
    text_rect = text[0]  .get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 250))
    SCREEN.blit(text[0], text_rect)
    pygame.display.flip()


# Initialisation de Pygame
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load(fichier_musique)

image = pygame.image.load("fond.png")
image = pygame.transform.scale(image, (800, 1000))
image_rect = image.get_rect()

image_game_over = pygame.image.load("fond_game_over.png")
image_game_over = pygame.transform.scale(image_game_over, (800, 1000))
image_rect_gameover = image.get_rect()

image_menu = pygame.image.load("fond_menu.png")
image_menu = pygame.transform.scale(image_menu, (800, 1000))
image_rect_menu = image.get_rect()

while True :
    charger_fichier_score()
    font = pygame.font.Font(None, 30)
    clock = pygame.time.Clock()
    menu_running = True
    while menu_running:
        sphere_active = True
        score_sphere = random.randint(5, 70)
        sphere_x = SCREEN_WIDTH - 50
        sphere_y = random.randint(300, SCREEN_HEIGHT - 300)
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    if image_choisie == 5:
                        image_choisie = 0
                    else:
                        image_choisie += 1
                elif event.key == pygame.K_LEFT:
                    if image_choisie == 0:
                        image_choisie = 5
                    else:
                        image_choisie -= 1

                elif event.type == pygame.QUIT:
                    menu_running = False
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()
                elif event.key == pygame.K_m:
                    if music == True:
                        music = False
                        pygame.mixer.music.pause()
                    else:
                        music = True
                        pygame.mixer.music.play()
                elif event.key == pygame.K_RETURN:
                    menu_running = False
                    pop_up_get_ready()
                    clock = pygame.time.Clock()
                    running = True
                    score = 0
                    while running:
                        if score < 10:
                            pipe_speed = 5
                        elif score < 20:
                            pipe_speed = 6
                        elif score < 30:
                            pipe_speed = 7
                        elif score < 40:
                            pipe_speed = 8
                        elif score < 50:
                            pipe_speed = 9
                        else:
                            pipe_speed = 10
                        if score < 70 :
                            pipe_gap = 200
                        elif score < 80:
                            pipe_gap = 190
                        elif score < 90:
                            pipe_gap = 180
                        elif score < 100:
                            pipe_gap = 170
                        elif score < 110:
                            pipe_gap = 160
                        elif score < 120:
                            pipe_gap = 150
                        else:
                            pipe_gap = 140
                        if score < 20:
                            image = pygame.image.load("fond.png")
                            image = pygame.transform.scale(image, (800, 1000))
                        elif score < 40:
                            image = pygame.image.load("fond2.png")
                            image = pygame.transform.scale(image, (800, 1000))
                        else:
                            image = pygame.image.load("fond3.png")
                            image = pygame.transform.scale(image, (800, 1000))
                        for event in pygame.event.get():
                            if event.type == pygame.QUIT:
                                running = False
                            elif event.type == pygame.KEYDOWN:
                                if event.key == pygame.K_SPACE:
                                    bird_drop_speed = bird_jump

                        if bird_x >= sphere_x - 20 and bird_x <= sphere_x + 20:
                            if bird_y >= sphere_y -20 and bird_y <= sphere_y + 20:
                                collision = True
                                sphere_active = False
                                SCREEN.blit(image, image_rect)
                                pause_start_time = pygame.time.get_ticks()
                                WHITE = RED

                        if collision == True:
                            pipe_collision = False
                            if pipe_collision == False:
                                elapsed_time = pygame.time.get_ticks() - pause_start_time
                                if elapsed_time >= pause_duration:
                                    pipe_collision = True
                                    collision = False
                                    WHITE = (255, 255, 255)

                        bird_drop_speed += 1
                        bird_y += bird_drop_speed

                        pipe_x -= pipe_speed
                        if pipe_x <= -pipe_width:
                            pipe_x = SCREEN_WIDTH
                            pipe_height = [random.randint(300, 800) for _ in range(2)]
                            pipe_passed = False


                        if pipe_collision == True:
                            if bird_x + bird_size > pipe_x and bird_x < pipe_x + pipe_width:
                                if bird_y < pipe_height[0] or bird_y + bird_size > pipe_height[0] + pipe_gap:
                                    running = False
                                    wait = True
                                    pop_up_fin()
                                    SCREEN.fill(WHITE)
                                    time.sleep(3)
                                    pseudo_running = True
                                    pseudo = ""
                                    if score > int(tableau_scores[4][1]):
                                        while pseudo_running:
                                            SCREEN.fill(WHITE)
                                            titre = "Entrer un pseudo : "
                                            text_titre = font.render(titre, True, RED)
                                            text_rectangle = text_titre.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 150))
                                            SCREEN.blit(text_titre, text_rectangle)
                                            for event in pygame.event.get():
                                                if event.type == pygame.QUIT:
                                                    pseudo_running = False
                                                elif event.type == pygame.KEYDOWN:
                                                    if event.key == pygame.K_RETURN:  # Si l'utilisateur appuie sur Entrée
                                                            pseudo_running = False
                                                    elif event.key == pygame.K_BACKSPACE:  # Si l'utilisateur appuie sur Retour arrière
                                                            pseudo = pseudo[:-1]
                                                    elif event.key == pygame.K_SPACE:
                                                            pseudo = pseudo
                                                    else:
                                                        pseudo += event.unicode


                                            text_pseudo = font.render(pseudo, BLACK, (0, 0, 0, 0))
                                            text_rect = text_pseudo.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
                                            SCREEN.blit(text_pseudo, text_rect)
                                            pygame.display.flip()
                                    update_scores()
                                    enregistrer_scores()
                                    charger_fichier_score()
                                    afficher_tableau_scores(tableau_scores)
                                    while wait :
                                        for event in pygame.event.get():
                                            if event.type == pygame.KEYDOWN:
                                                if event.key == pygame.K_a:
                                                    init_parameter()
                                                    wait = False
                        if not pipe_passed and bird_x > pipe_x + pipe_width:
                            pipe_passed = True
                            score += 1


                        SCREEN.blit(image, image_rect)
                        if sphere_active == True :
                            if score_sphere <= score:
                                sphere = pygame.draw.circle(SCREEN, RED, (sphere_x, sphere_y), 15)
                                if score_sphere < 10:
                                    sphere_x -= 5
                                elif score_sphere < 20:
                                    sphere_x -= 6
                                elif score_sphere < 30:
                                    sphere_x -= 7
                                elif score_sphere < 40:
                                    sphere_x -= 8
                                elif score_sphere < 50:
                                    sphere_x -= 9
                                else:
                                    sphere_x -= 10

                        selected_bird = pygame.transform.scale(list_bird[image_choisie], (30, 30))
                        SCREEN.blit(selected_bird, (bird_x, bird_y))
                        pygame.draw.rect(SCREEN, WHITE, [pipe_x, 0, pipe_width, pipe_height[0]])
                        pygame.draw.rect(SCREEN, WHITE, [pipe_x, pipe_height[0] + pipe_gap, pipe_width,
                                                         SCREEN_HEIGHT - pipe_height[0] - pipe_gap])
                        draw_textmenu(f"Score: {score}", pygame.font.Font(None, 36), WHITE, SCREEN_WIDTH // 2, 50)

                        pygame.display.flip()
                        clock.tick(120)

        SCREEN.blit(image_menu, image_rect_menu)
        font = pygame.font.Font(None, 70)
        draw_textmenu("Flappy Bird", font, WHITE, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4 - 100)
        font = pygame.font.Font(None, 50)
        draw_textmenu("Appuyez sur ENTREE pour commencer", font, YELLOW, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 25)
        draw_textmenu("Appuyez sur ECHAP pour quitter", font, BLACK, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4 + 440)
        forme = pygame.font.Font(None, 35)
        draw_textmenu("Appuyez sur M pour pour lancer/mettre en pause la musique", forme, BLACK, SCREEN_WIDTH // 2,SCREEN_HEIGHT // 2 + 390)
        afficher_menu()
        pygame.display.flip()
        clock.tick(120)


