import pygame
import mysql.connector

# Database config
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'db_game'
}

# Pygame setup
pygame.init()
WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Hive Leaderboards")
clock = pygame.time.Clock()

# Fonts
FONT = pygame.font.SysFont("Arial", 24, bold=True)
HEADER_FONT = pygame.font.SysFont("Arial", 18, bold=True)

# Cyberpunk Color Scheme
BG_COLOR = (15, 15, 26)
BOX_COLOR = (0, 128, 255)        # Electric blue
HOVER_COLOR = (255, 105, 180)    # Hot pink
ROW_BG_COLOR = (20, 20, 40)      # Dark navy for rows
ROW_BORDER_COLOR = (0, 255, 255) # Neon cyan
HEADER_TEXT_COLOR = (255, 0, 255) # Magenta
ROW_TEXT_COLOR = (255, 255, 0)    # Neon yellow
TITLE_COLOR = (0, 255, 128)      # Bright green

# Leaderboard configurations
leaderboards = [
    {'title': 'Brick Buster', 'table': 'brickbuster_leaderboard',
     'columns': ['player_id', 'player_name', 'total_score', 'highest_level', 'difficulty', 'last_played']},
    {'title': 'Hangman', 'table': 'hangman_leaderboard',
     'columns': ['player_id', 'player_name', 'score']},
    {'title': 'Maze', 'table': 'maze_leaderboard',
     'columns': ['player_id', 'player_name', 'points']},
    {'title': 'Tic Tac Toe', 'table': 'tictactoe_leaderboard',
     'columns': ['player_id', 'player_name', 'wins', 'losses', 'ties']},
    {'title': 'Trapper', 'table': 'trapper_leaderboard',
     'columns': ['player_id', 'player_name', 'time_survived', 'walls_placed']}
]

# Button setup
button_width = 180
button_height = 50
button_margin = 10
button_rects = []
for i, lb in enumerate(leaderboards):
    x = 30 + (button_width + button_margin) * i
    y = 30
    button_rects.append(pygame.Rect(x, y, button_width, button_height))

current_lb_index = 0

def fetch_leaderboard_data(table, columns):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    # Build the column list for SQL
    # We remove 'player_name' because it's not in leaderboard tables but in players table
    leaderboard_cols = [col for col in columns if col != 'player_name']

    # Compose SQL query with JOIN to get player_name from players table
    # Assuming 'player_id' is always present in leaderboard table
    query = f"""
        SELECT lb.player_id, p.player_name, {', '.join(['lb.' + col for col in leaderboard_cols if col != 'player_id'])}
        FROM {table} lb
        LEFT JOIN players p ON lb.player_id = p.player_uid
        ORDER BY {leaderboard_cols[1] if len(leaderboard_cols) > 1 else leaderboard_cols[0]} DESC
        LIMIT 15
    """
    cursor.execute(query)
    data = cursor.fetchall()
    conn.close()
    return data

def draw_buttons():
    for i, lb in enumerate(leaderboards):
        color = HOVER_COLOR if i == current_lb_index else BOX_COLOR
        pygame.draw.rect(screen, color, button_rects[i], border_radius=8)
        text_surf = FONT.render(lb['title'], True, (0, 0, 0))
        text_rect = text_surf.get_rect(center=button_rects[i].center)
        screen.blit(text_surf, text_rect)

def draw_leaderboard():
    lb = leaderboards[current_lb_index]
    data = fetch_leaderboard_data(lb['table'], lb['columns'])

    # Column widths
    col_widths = []
    total_width = WIDTH - 40  # 20px margin each side
    num_cols = len(lb['columns'])
    base_col_width = total_width // num_cols
    for _ in lb['columns']:
        col_widths.append(base_col_width)

    # Starting positions
    start_x = 20
    header_y = 100
    entry_y = header_y + 40
    entry_height = 30
    row_padding = 10

    # Draw header row
    for i, col_name in enumerate(lb['columns']):
        header_text = col_name.upper()
        header_surf = HEADER_FONT.render(header_text, True, HEADER_TEXT_COLOR)
        header_rect = header_surf.get_rect(midleft=(start_x, header_y))
        screen.blit(header_surf, header_rect)
        start_x += col_widths[i]

    # Draw entries
    for row in data:
        start_x = 20
        # Row background
        row_rect = pygame.Rect(20, entry_y - entry_height // 2, total_width, entry_height)
        pygame.draw.rect(screen, ROW_BG_COLOR, row_rect, border_radius=5)
        pygame.draw.rect(screen, ROW_BORDER_COLOR, row_rect, 2, border_radius=5)

        for i, item in enumerate(row):
            text = str(item)
            text_surf = FONT.render(text, True, ROW_TEXT_COLOR)
            while text_surf.get_width() > col_widths[i] - 10 and len(text) > 3:
                text = text[:-4] + "..."
                text_surf = FONT.render(text, True, ROW_TEXT_COLOR)

            text_rect = text_surf.get_rect(midleft=(start_x + 5, entry_y))
            screen.blit(text_surf, text_rect)
            start_x += col_widths[i]

        entry_y += entry_height + row_padding

def main():
    global current_lb_index
    running = True

    while running:
        screen.fill(BG_COLOR)
        draw_buttons()
        draw_leaderboard()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                for i, rect in enumerate(button_rects):
                    if rect.collidepoint(event.pos):
                        current_lb_index = i

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()

if __name__ == "__main__":
    main()
