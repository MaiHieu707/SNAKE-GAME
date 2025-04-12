import pygame
import random
import sys


pygame.init()

#DEFINE WINDOW
ROWS = 25 #DÒNG
COLUMNS = 25 #CỘT

TILE_SIZE = 40

WINDOW_WIDTH = ROWS * TILE_SIZE
WINDOW_LENGTH = COLUMNS * TILE_SIZE

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_LENGTH))
pygame.display.set_caption("SNAKE")

#DEFINE COLOR
BLACK = (0, 0, 0)
GRAY = (192, 192, 192)
WHITE = (255, 255, 255)

RED = (204, 0, 0)
PURPLE = (102, 0 ,204)
LIGHT_GREEN = (102, 255, 102)
DARK_GREEN = (102, 204, 0)
BLUE = (0, 128, 255)
YELLOW = (255, 255, 0)

#DEFINE FONT
font = pygame.font.Font(None, 80)
font_difficulty = pygame.font.Font(None, 125)
font_level = pygame.font.Font(None, 100)
font_over = pygame.font.Font(None, 180)
font_score = pygame.font.Font(None, 40)


#FPS
FPS = 30
clock = pygame.time.Clock()

#GAME_STATE
game_state = "difficulty"

#DIFFICULTY_STATE MATERIAL
block_1 = pygame.Rect(200,150,600,700)
block_2 = pygame.Rect(250,350,500,450)
block_easy = pygame.Rect(300,370,400,110)
block_mid = pygame.Rect(300,520,400,110)
block_hard = pygame.Rect(300,670,400,110)

block_difficulty = [
    (block_1, WHITE),
    (block_2, BLUE),
    (block_easy, LIGHT_GREEN),
    (block_mid, YELLOW),
    (block_hard, RED),
    
]

#TEXT
text_difficulty = font_difficulty.render("DIFFICULTY", True, BLACK)

level_1 = font_level.render("EASY", True, BLACK)
level_1_pos = level_1.get_rect(center = block_easy.center)

level_2 = font_level.render("MEDIUM", True, BLACK)
level_2_pos = level_2.get_rect(center = block_mid.center)

level_3 = font_level.render("HARD", True, BLACK)
level_3_pos = level_3.get_rect(center = block_hard.center)

text_level = [
    (text_difficulty, (250,200)),
    (level_1, level_1_pos),
    (level_2, level_2_pos),
    (level_3, level_3_pos),
    
]


#GLASS
def DRAW_GRASS():
    for row in range(ROWS):
            for column in range(COLUMNS):
                if (row + column) %2 == 0:
                    color = LIGHT_GREEN
                else:
                    color = DARK_GREEN
                    
                pygame.draw.rect(
                    screen,
                    color,
                    (row * TILE_SIZE, column * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                )
            
            
#SNAKE

#SNAKE HEAD
snake_head_pos = [ROWS // 2, COLUMNS // 2]
snake_head_block = pygame.Rect(
    snake_head_pos[0] * TILE_SIZE,
    snake_head_pos[1] * TILE_SIZE,
    TILE_SIZE,
    TILE_SIZE
)


#SNAKE BODY
snake_body_pos = []


#MOVE
direction = "LEFT"


#APPLE
apple_pos = [random.randint(0, ROWS - 1), random.randint(0, COLUMNS - 1)]


def spawn_apple():
    while True:
        new_pos = [random.randint(0, ROWS - 1), random.randint(0, COLUMNS - 1)]
        # Kiểm tra không trùng với đầu hoặc thân rắn
        if new_pos != snake_head_pos and new_pos not in snake_body_pos:
            return new_pos

LEVEL = 1

move_timer = 0  # Bộ đếm thời gian
move_delay = 0.0

SCORES = 0

def RESET():
    global snake_head_pos, snake_body_pos, direction, apple_pos, move_timer, move_delay, SCORES
    
    snake_head_pos = [ROWS // 2, COLUMNS // 2]
    snake_body_pos = []
    direction = "LEFT"
    apple_pos = [random.randint(0, ROWS - 1), random.randint(0, COLUMNS - 1)]
    move_timer = 0
    move_delay = 0.0
    SCORES = 0

      
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if game_state == "difficulty": 
                if event.button == 1:
                    if block_easy.collidepoint(mouse_pos):
                        LEVEL = 1
                        game_state = "playing"
                    elif block_mid.collidepoint(mouse_pos):
                        LEVEL = 2
                        game_state = "playing"
                    elif block_hard.collidepoint(mouse_pos):
                        LEVEL = 3
                        game_state = "playing"
                        
            elif game_state == "game_over":
                if event.button == 1:
                    if block_restart.collidepoint(mouse_pos):
                        RESET()
                        game_state = "difficulty"
                      
        elif event.type == pygame.KEYDOWN:        
            if game_state == "playing":  # Chỉ điều khiển khi chơi
                if (event.key == pygame.K_UP or event.key == pygame.K_w) and direction != "DOWN":
                    direction = "UP"
                elif (event.key == pygame.K_DOWN or event.key == pygame.K_s) and direction != "UP":
                    direction = "DOWN"
                elif (event.key == pygame.K_LEFT or event.key == pygame.K_a) and direction != "RIGHT":
                    direction = "LEFT"
                elif (event.key == pygame.K_RIGHT or event.key == pygame.K_d) and direction != "LEFT":
                    direction = "RIGHT"
            
            elif game_state == "game_over":
                if (event.key == pygame.K_RETURN):
                    RESET()
                    game_state = "difficulty"
    
    
    if game_state == "difficulty":
        # Vẽ màn hình chọn độ khó
        screen.fill(BLACK)
        
        for blocks, colors in block_difficulty:
            pygame.draw.rect(screen, colors, blocks)
            
        for texts, pos in text_level:
            screen.blit(texts, pos)
            
    elif game_state == "playing":
        
        DRAW_GRASS()
        
        #LEVEL
        if LEVEL == 1:
            move_delay = 3  # Chậm
        elif LEVEL == 2:
            move_delay = 1.5  # Trung bình
        elif LEVEL == 3:
            move_delay = 0.5  # Nhanh
            
        # Cập nhật timer
        move_timer += 1 / FPS  # Tăng theo thời gian mỗi frame
        if move_timer >= move_delay:
        # Di chuyển rắn
            old_head = list(snake_head_pos)
            if direction == "RIGHT":
                snake_head_pos[0] += 1
            elif direction == "LEFT":
                snake_head_pos[0] -= 1
            elif direction == "UP":
                snake_head_pos[1] -= 1
            elif direction == "DOWN":
                snake_head_pos[1] += 1
                
            # Chạm biên -> Game over
            if (snake_head_pos[0] < 0 or snake_head_pos[0] >= ROWS or 
                snake_head_pos[1] < 0 or snake_head_pos[1] >= COLUMNS):
                game_state = "game_over"  

            # Đầu va vào thân -> Game over
            elif (snake_head_pos in snake_body_pos):
                game_state = "game_over"
            
            else:
                snake_head_block = pygame.Rect(
                    snake_head_pos[0] * TILE_SIZE,
                    snake_head_pos[1] * TILE_SIZE,
                    TILE_SIZE,
                    TILE_SIZE
                )
                
                snake_body_pos.insert(0, old_head)
                if snake_head_pos == apple_pos:
                    SCORES = SCORES + 1
                    apple_pos = spawn_apple()  # Tạo táo mới
                    # Không pop() để rắn dài ra
                    
                else:
                    if len(snake_body_pos) > 2:  # Giữ độ dài tối đa nếu không ăn
                        snake_body_pos.pop()

                move_timer = 0  # Reset timer
        
        #APPLE
        pygame.draw.circle(
            screen,
            RED,  
            (apple_pos[0] * TILE_SIZE + TILE_SIZE // 2, apple_pos[1] * TILE_SIZE + TILE_SIZE // 2),  # Tâm vòng tròn
            TILE_SIZE // 2  # Bán kính
        )
        
        #SNAKE
        pygame.draw.rect(screen, PURPLE, snake_head_block)
        for segment in snake_body_pos:
            pygame.draw.rect(screen, BLUE, (segment[0] * TILE_SIZE, segment[1] * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            
        #SCORES
        text_score = font_score.render(f"SCORES: {SCORES}", True, BLACK)
        screen.blit(text_score, (50,50))
        
            
            
    elif game_state == "game_over":   
        screen.fill(BLACK)
        
        text_over = font_over.render("GAME OVER", True, WHITE)
        text_over_pos = text_over.get_rect(center = (WINDOW_WIDTH // 2, 400))
        screen.blit(text_over, text_over_pos)
        
        block_restart = pygame.Rect(300,550,400,100)
        pygame.draw.rect(screen, GRAY, block_restart)
        
        text_restart = font.render("RESTART", True, BLUE)
        text_restart_pos = text_restart.get_rect(center = block_restart.center)
        screen.blit(text_restart, text_restart_pos)
        
        #SCORES
        text_score = font_score.render(f"SCORES: {SCORES}", True, WHITE)
        text_score_pos = text_score.get_rect(center = (WINDOW_WIDTH // 2, WINDOW_LENGTH // 2))
        screen.blit(text_score, text_score_pos)

        
    pygame.display.flip()
    
pygame.quit()
sys.exit()