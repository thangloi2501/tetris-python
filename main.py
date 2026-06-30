import pygame
import random
import sys

# ── Cài đặt màn hình ──────────────────────────────────────────────────────────
COLS, ROWS = 10, 20
CELL = 32                          # pixel mỗi ô
SIDE_W = 200                       # bảng thông tin bên phải
WIDTH  = COLS * CELL + SIDE_W
HEIGHT = ROWS * CELL
FPS    = 60

# ── Màu sắc ───────────────────────────────────────────────────────────────────
BLACK  = (0,   0,   0)
GRAY   = (40,  40,  40)
WHITE  = (255, 255, 255)
CYAN   = (0,   240, 240)   # I
YELLOW = (240, 240, 0)     # O
PURPLE = (160, 0,   240)   # T
GREEN  = (0,   240, 0)     # S
RED    = (240, 0,   0)     # Z
BLUE   = (0,   0,   240)   # J
ORANGE = (240, 160, 0)     # L

# ── Định nghĩa các mảnh Tetromino ────────────────────────────────────────────
SHAPES = {
    'I': {'color': CYAN,
          'cells': [[0,0],[1,0],[2,0],[3,0]]},
    'O': {'color': YELLOW,
          'cells': [[0,0],[1,0],[0,1],[1,1]]},
    'T': {'color': PURPLE,
          'cells': [[1,0],[0,1],[1,1],[2,1]]},
    'S': {'color': GREEN,
          'cells': [[1,0],[2,0],[0,1],[1,1]]},
    'Z': {'color': RED,
          'cells': [[0,0],[1,0],[1,1],[2,1]]},
    'J': {'color': BLUE,
          'cells': [[0,0],[0,1],[1,1],[2,1]]},
    'L': {'color': ORANGE,
          'cells': [[2,0],[0,1],[1,1],[2,1]]},
}

# ── Xoay mảnh 90° theo chiều kim đồng hồ ─────────────────────────────────────
def rotate(cells):
    max_x = max(c[0] for c in cells)
    return [[ max_x - c[1], c[0] ] for c in cells]

# ── Chuẩn hoá về gốc (0,0) ───────────────────────────────────────────────────
def normalize(cells):
    min_x = min(c[0] for c in cells)
    min_y = min(c[1] for c in cells)
    return [[c[0]-min_x, c[1]-min_y] for c in cells]

# ── Mảnh đang rơi ────────────────────────────────────────────────────────────
class Piece:
    def __init__(self, kind=None):
        self.kind  = kind or random.choice(list(SHAPES.keys()))
        self.color = SHAPES[self.kind]['color']
        self.cells = [list(c) for c in SHAPES[self.kind]['cells']]
        # Spawn ở giữa trên cùng
        self.x = COLS // 2 - 2
        self.y = 0

    def get_blocks(self):
        return [[self.x + c[0], self.y + c[1]] for c in self.cells]

    def rotate_cw(self):
        self.cells = normalize(rotate(self.cells))

# ── Logic bảng ───────────────────────────────────────────────────────────────
class Board:
    def __init__(self):
        self.grid = [[None]*COLS for _ in range(ROWS)]

    def is_valid(self, blocks):
        for bx, by in blocks:
            if bx < 0 or bx >= COLS or by >= ROWS:
                return False
            if by >= 0 and self.grid[by][bx]:
                return False
        return True

    def lock(self, piece):
        for bx, by in piece.get_blocks():
            if 0 <= by < ROWS:
                self.grid[by][bx] = piece.color

    def clear_lines(self):
        full = [r for r in range(ROWS) if all(self.grid[r])]
        for r in full:
            del self.grid[r]
            self.grid.insert(0, [None]*COLS)
        return len(full)

    def draw(self, surface):
        # Nền
        surface.fill(BLACK, (0, 0, COLS*CELL, HEIGHT))
        # Lưới mờ
        for r in range(ROWS):
            for c in range(COLS):
                pygame.draw.rect(surface, GRAY,
                                 (c*CELL, r*CELL, CELL-1, CELL-1), 1)
        # Ô đã đặt
        for r in range(ROWS):
            for c in range(COLS):
                if self.grid[r][c]:
                    pygame.draw.rect(surface, self.grid[r][c],
                                     (c*CELL, r*CELL, CELL-1, CELL-1))

# ── Vẽ mảnh ──────────────────────────────────────────────────────────────────
def draw_piece(surface, piece, ox=0, oy=0):
    for bx, by in piece.get_blocks():
        px = ox + bx * CELL
        py = oy + by * CELL
        if py >= 0:
            pygame.draw.rect(surface, piece.color,
                             (px, py, CELL-1, CELL-1))

# Vẽ ghost (bóng mờ nơi mảnh sẽ đáp xuống)
def draw_ghost(surface, piece, board):
    ghost = Piece(piece.kind)
    ghost.cells = [list(c) for c in piece.cells]
    ghost.x, ghost.y = piece.x, piece.y
    ghost.color = tuple(max(0, v-180) for v in piece.color)
    while board.is_valid([[ghost.x+c[0], ghost.y+c[1]+1] for c in ghost.cells]):
        ghost.y += 1
    for bx, by in ghost.get_blocks():
        if by >= 0:
            pygame.draw.rect(surface, ghost.color,
                             (bx*CELL, by*CELL, CELL-1, CELL-1))

# ── Vẽ panel bên phải ────────────────────────────────────────────────────────
def draw_side(surface, font, score, level, lines, next_piece):
    ox = COLS * CELL
    surface.fill((20, 20, 20), (ox, 0, SIDE_W, HEIGHT))

    def label(text, y, color=WHITE):
        surface.blit(font.render(text, True, color), (ox+16, y))

    label('TETRIS', 20, CYAN)
    label(f'Score',  80)
    label(f'{score}', 108, YELLOW)
    label(f'Lines',  160)
    label(f'{lines}', 188, YELLOW)
    label(f'Level',  240)
    label(f'{level}', 268, YELLOW)
    label('Next',    320)

    # Vẽ mảnh tiếp theo
    preview = Piece(next_piece.kind)
    preview.x = 0
    preview.y = 0
    for bx, by in preview.get_blocks():
        pygame.draw.rect(surface, preview.color,
                         (ox + 20 + bx*CELL, 350 + by*CELL, CELL-1, CELL-1))

    # Hướng dẫn
    small = pygame.font.SysFont('monospace', 14)
    tips = ['← → Di chuyển', '↑  Xoay', '↓  Rơi nhanh',
            'Space: Rơi thẳng', 'P:  Tạm dừng', 'R:  Chơi lại']
    for i, t in enumerate(tips):
        surface.blit(small.render(t, True, (180,180,180)), (ox+8, HEIGHT-160+i*22))

# ── Màn hình game over ────────────────────────────────────────────────────────
def draw_game_over(surface, font, score):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    surface.blit(overlay, (0, 0))
    big = pygame.font.SysFont('monospace', 40, bold=True)
    surface.blit(big.render('GAME OVER', True, RED),   (WIDTH//2-120, HEIGHT//2-60))
    surface.blit(font.render(f'Score: {score}', True, WHITE), (WIDTH//2-70, HEIGHT//2))
    surface.blit(font.render('R - Chơi lại', True, WHITE),    (WIDTH//2-80, HEIGHT//2+40))
    surface.blit(font.render('Q - Thoát',    True, WHITE),    (WIDTH//2-60, HEIGHT//2+75))

# ── Tính tốc độ rơi theo level ────────────────────────────────────────────────
def fall_interval(level):
    return max(100, 600 - (level - 1) * 50)

# ── Vòng lặp chính ───────────────────────────────────────────────────────────
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('Tetris – Python')
    clock  = pygame.time.Clock()
    font   = pygame.font.SysFont('monospace', 24, bold=True)

    def new_game():
        board       = Board()
        piece       = Piece()
        next_piece  = Piece()
        score       = 0
        total_lines = 0
        level       = 1
        game_over   = False
        paused      = False
        fall_timer  = pygame.time.get_ticks()
        return board, piece, next_piece, score, total_lines, level, game_over, paused, fall_timer

    board, piece, next_piece, score, total_lines, level, game_over, paused, fall_timer = new_game()

    SCORE_TABLE = {1: 100, 2: 300, 3: 500, 4: 800}

    while True:
        now = pygame.time.get_ticks()

        # ── Xử lý sự kiện ────────────────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_q, pygame.K_ESCAPE):
                    pygame.quit(); sys.exit()

                if event.key == pygame.K_r:
                    board, piece, next_piece, score, total_lines, level, game_over, paused, fall_timer = new_game()
                    continue

                if game_over:
                    continue

                if event.key == pygame.K_p:
                    paused = not paused
                    if not paused:
                        fall_timer = pygame.time.get_ticks()

                if paused:
                    continue

                # Di chuyển ngang
                if event.key == pygame.K_LEFT:
                    new_blocks = [[piece.x+c[0]-1, piece.y+c[1]] for c in piece.cells]
                    if board.is_valid(new_blocks):
                        piece.x -= 1

                if event.key == pygame.K_RIGHT:
                    new_blocks = [[piece.x+c[0]+1, piece.y+c[1]] for c in piece.cells]
                    if board.is_valid(new_blocks):
                        piece.x += 1

                # Xoay
                if event.key == pygame.K_UP:
                    old_cells = [list(c) for c in piece.cells]
                    piece.rotate_cw()
                    # Wall kick đơn giản
                    if not board.is_valid(piece.get_blocks()):
                        for dx in [1, -1, 2, -2]:
                            piece.x += dx
                            if board.is_valid(piece.get_blocks()):
                                break
                            piece.x -= dx
                        else:
                            piece.cells = old_cells

                # Rơi mềm (soft drop)
                if event.key == pygame.K_DOWN:
                    new_blocks = [[piece.x+c[0], piece.y+c[1]+1] for c in piece.cells]
                    if board.is_valid(new_blocks):
                        piece.y += 1
                        score += 1
                        fall_timer = now

                # Rơi cứng (hard drop)
                if event.key == pygame.K_SPACE:
                    while board.is_valid([[piece.x+c[0], piece.y+c[1]+1] for c in piece.cells]):
                        piece.y += 1
                        score += 2
                    board.lock(piece)
                    cleared = board.clear_lines()
                    if cleared:
                        total_lines += cleared
                        score += SCORE_TABLE.get(cleared, 0) * level
                        level = total_lines // 10 + 1
                    piece = next_piece
                    next_piece = Piece()
                    fall_timer = now
                    if not board.is_valid(piece.get_blocks()):
                        game_over = True

        # ── Rơi tự động ──────────────────────────────────────────────────────
        if not game_over and not paused:
            if now - fall_timer >= fall_interval(level):
                new_blocks = [[piece.x+c[0], piece.y+c[1]+1] for c in piece.cells]
                if board.is_valid(new_blocks):
                    piece.y += 1
                else:
                    board.lock(piece)
                    cleared = board.clear_lines()
                    if cleared:
                        total_lines += cleared
                        score += SCORE_TABLE.get(cleared, 0) * level
                        level = total_lines // 10 + 1
                    piece = next_piece
                    next_piece = Piece()
                    if not board.is_valid(piece.get_blocks()):
                        game_over = True
                fall_timer = now

        # ── Vẽ ───────────────────────────────────────────────────────────────
        board.draw(screen)
        if not game_over:
            # draw_ghost(screen, piece, board)
            draw_piece(screen, piece)
        draw_side(screen, font, score, level, total_lines, next_piece)

        if paused and not game_over:
            big = pygame.font.SysFont('monospace', 40, bold=True)
            screen.blit(big.render('PAUSED', True, WHITE),
                        (COLS*CELL//2 - 70, HEIGHT//2 - 20))

        if game_over:
            draw_game_over(screen, font, score)

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == '__main__':
    main()
