import pygame

#initializing pygame
pygame.init()
pygame.font.init()

#screen coordinates and initialization
WIDTH = 950
HEIGHT = 750
ROWS = 6
COLS = 7
cell_width = WIDTH // 7
cell_height = HEIGHT // 6
screen = pygame.display.set_mode((WIDTH, HEIGHT))
current_screen = "menu"

#game status
game_over = False
winner = 0  # 0 = ongoing, 1 = Player 1, 2 = Player 2, 3 = draw

#setting game logo and name
pygame.display.set_caption("Connect 4")
icon = pygame.image.load('images/logo.png')
pygame.display.set_icon(icon)

#writing font
font = pygame.font.SysFont("arial", 50)

#'CONNECT4' word
def connect(x):
    connect_word = pygame.image.load('images/connect.png')
    screen.blit(connect_word, (x, -313))
def four(y):
    four = pygame.image.load('images/four.png')
    screen.blit(four, (250, y))




#game pages
def menu_screen():
    global start_y
    connect(connect_x)
    four(four_y)
    start = font.render("PRESS ENTER", True, (250, 250, 0))
    screen.blit(start, (330, start_y))
    if start_y > 400:
        start_y -= 5


def game_screen():
    for row in range(ROWS):
        for col in range(COLS):
            rect = pygame.Rect(
                col * cell_width,
                row * cell_height,
                cell_width,
                cell_height
            )
            pygame.draw.rect(screen, (0, 0, 255), rect, 2)


#check win and lose or draw
def check_win(board, player):
    for row in range(ROWS):
        for col in range(COLS - 3):
            if all(board[row][col+i] == player for i in range(4)):
                return True
    for col in range(COLS):
        for row in range(ROWS - 3):
            if all(board[row+i][col] == player for i in range(4)):
                return True
    for row in range(ROWS - 3):
        for col in range(COLS - 3):
            if all(board[row+i][col+i] == player for i in range(4)):
                return True
    for row in range(3, ROWS):
        for col in range(COLS - 3):
            if all(board[row-i][col+i] == player for i in range(4)):
                return True
    return False


def check_draw(board):
    for row in board:
        for cell in row:
            if cell == 0:
                return False
    return True

#winning or draw message 
def show_message(text, color=(255, 255, 0)):
    message = font.render(text, True, color)
    text_rect = message.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(message, text_rect)




#start point of game structures 
connect_x = 100 - WIDTH
four_y = 50 - HEIGHT
start_y = 800


#movement of '4' in 'CONNECT4' word
four_animation = False
##alternation of discs(red and yellow)
disc_alter = True

#matrix(list 2D) for storing values and check it for game end
board = [[0 for _ in range(COLS)] for _ in range(ROWS)]
disc_alter = True


#frames
running = True
while running:
#current screen and animations
    screen.fill((13, 27, 42))
    if current_screen == "menu":
        menu_screen()
    elif current_screen == "game":
        game_screen()
    if connect_x < -130:
        connect_x += 10
    if connect_x >= -130:
        four_animation = True
    if four_y < -230 and four_animation:
        four_y += 10

#drawing circles
    for row in range(ROWS):
        for col in range(COLS):
            if board[row][col] == 1:
                pygame.draw.circle(
                    screen,
                    (255, 0, 0),
                    (col * cell_width + cell_width // 2,
                    row * cell_height + cell_height // 2),
                    45
                )
            elif board[row][col] == 2:
                pygame.draw.circle(
                    screen,
                    (255, 255, 0),
                    (col * cell_width + cell_width // 2,
                    row * cell_height + cell_height // 2),
                    45
                )
#events from user
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                if current_screen == "menu":
                    current_screen = "game"
                elif current_screen == "game":
                    current_screen = "menu"
        elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mouse_x, _ = pygame.mouse.get_pos()
            col = mouse_x // cell_width
            if col < COLS:
                for row in reversed(range(ROWS)):
                    if board[row][col] == 0:
                        player = 1 if disc_alter else 2
                        board[row][col] = player
                        disc_alter = not disc_alter
                        
                        if check_win(board, player):
                            game_over = True
                            winner = player
                        elif check_draw(board):
                            game_over = True
                            winner = 3
                        break
#end message
    if game_over:
        if winner == 1:
            show_message("VINCITORE VINCITORE PLAYER 1 WINS!", (255, 0, 0))
        elif winner == 2:
            show_message("VINCITORE VINCITORE PLAYER 2 WINS!", (255, 255, 0))
        elif winner == 3:
            show_message("IT'S A DRAW!", (255, 255, 0))


    pygame.display.update()