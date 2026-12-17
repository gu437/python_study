"""
    2048
"""
import pygame
import random

# 初始化 Pygame
pygame.init()

# 游戏参数
WIDTH, HEIGHT = 400, 500
GRID_SIZE = 4
CELL_SIZE = WIDTH // GRID_SIZE
FPS = 30

# 颜色定义
BACKGROUND_COLOR = (187, 173, 160)
GRID_COLOR = (205, 193, 180)
EMPTY_CELL_COLOR = (205, 193, 180)
FONT_COLOR = (119, 110, 101)
SCORE_COLOR = (238, 228, 218)

# 方块颜色映射
TILE_COLORS = {
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46),
}

# 创建游戏窗口
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2048")

# 字体
try:
    font_large = pygame.font.Font(None, 60)
    font_medium = pygame.font.Font(None, 40)
    font_small = pygame.font.Font(None, 30)
except:
    font_large = pygame.font.SysFont("arial", 60)
    font_medium = pygame.font.SysFont("arial", 40)
    font_small = pygame.font.SysFont("arial", 30)


class Game2048:
    def __init__(self):
        self.grid = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
        self.score = 0
        self.best_score = 0
        self.game_over = False
        self.won = False
        self.continue_after_win = False
        self.add_new_tile()
        self.add_new_tile()

    def add_new_tile(self):
        """在空白位置随机添加一个 2 或 4"""
        empty_cells = [(r, c) for r in range(GRID_SIZE) for c in range(GRID_SIZE) if self.grid[r][c] == 0]
        if empty_cells:
            r, c = random.choice(empty_cells)
            self.grid[r][c] = 2 if random.random() < 0.9 else 4

    def slide_left(self, row):
        """向左滑动一行并合并"""
        new_row = [val for val in row if val != 0]
        merged = []
        i = 0
        while i < len(new_row):
            if i + 1 < len(new_row) and new_row[i] == new_row[i + 1]:
                merged.append(new_row[i] * 2)
                self.score += new_row[i] * 2
                if new_row[i] * 2 == 2048:
                    self.won = True
                i += 2
            else:
                merged.append(new_row[i])
                i += 1
        return merged + [0] * (GRID_SIZE - len(merged))

    def move_left(self):
        moved = False
        new_grid = []
        for row in self.grid:
            new_row = self.slide_left(row)
            if new_row != row:
                moved = True
            new_grid.append(new_row)
        self.grid = new_grid
        return moved

    def move_right(self):
        # 反转每一行，向左滑动，再反转回来
        self.grid = [row[::-1] for row in self.grid]
        moved = self.move_left()
        self.grid = [row[::-1] for row in self.grid]
        return moved

    def move_up(self):
        # 转置网格，向左滑动，再转置回来
        self.grid = [[self.grid[r][c] for r in range(GRID_SIZE)] for c in range(GRID_SIZE)]
        moved = self.move_left()
        self.grid = [[self.grid[r][c] for r in range(GRID_SIZE)] for c in range(GRID_SIZE)]
        return moved

    def move_down(self):
        # 转置 + 反转 + 向左滑动 + 反转 + 转置
        self.grid = [[self.grid[r][c] for r in range(GRID_SIZE)] for c in range(GRID_SIZE)]
        self.grid = [row[::-1] for row in self.grid]
        moved = self.move_left()
        self.grid = [row[::-1] for row in self.grid]
        self.grid = [[self.grid[r][c] for r in range(GRID_SIZE)] for c in range(GRID_SIZE)]
        return moved

    def is_game_over(self):
        """检查是否无法移动"""
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                if self.grid[r][c] == 0:
                    return False
                if c + 1 < GRID_SIZE and self.grid[r][c] == self.grid[r][c + 1]:
                    return False
                if r + 1 < GRID_SIZE and self.grid[r][c] == self.grid[r + 1][c]:
                    return False
        return True

    def handle_move(self, direction):
        """处理移动，返回是否移动成功"""
        if self.game_over:
            return False
        if self.won and not self.continue_after_win:
            return False

        moved = False
        if direction == "left":
            moved = self.move_left()
        elif direction == "right":
            moved = self.move_right()
        elif direction == "up":
            moved = self.move_up()
        elif direction == "down":
            moved = self.move_down()

        if moved:
            self.add_new_tile()
            if self.score > self.best_score:
                self.best_score = self.score
            if self.is_game_over():
                self.game_over = True
            return True
        return False

    def reset(self):
        self.__init__()


def draw_grid(game):
    screen.fill(BACKGROUND_COLOR)

    # 绘制分数区域
    score_rect = pygame.Rect(0, 0, WIDTH, 100)
    pygame.draw.rect(screen, (187, 173, 160), score_rect)

    score_text = font_medium.render(f"Score: {game.score}", True, SCORE_COLOR)
    best_text = font_small.render(f"Best: {game.best_score}", True, SCORE_COLOR)
    screen.blit(score_text, (20, 20))
    screen.blit(best_text, (20, 65))

    # 绘制游戏网格
    grid_rect = pygame.Rect(0, 100, WIDTH, WIDTH)
    pygame.draw.rect(screen, (187, 173, 160), grid_rect)

    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            x = c * CELL_SIZE
            y = 100 + r * CELL_SIZE
            rect = pygame.Rect(x + 4, y + 4, CELL_SIZE - 8, CELL_SIZE - 8)
            value = game.grid[r][c]

            # 单元格背景
            color = TILE_COLORS.get(value, (237, 194, 46)) if value != 0 else EMPTY_CELL_COLOR
            pygame.draw.rect(screen, color, rect, border_radius=8)

            # 数字
            if value != 0:
                if value < 100:
                    text = font_large.render(str(value), True, FONT_COLOR)
                elif value < 1000:
                    text = font_medium.render(str(value), True, FONT_COLOR)
                else:
                    text = font_small.render(str(value), True, FONT_COLOR)
                text_rect = text.get_rect(center=rect.center)
                screen.blit(text, text_rect)

    # 游戏结束 / 胜利提示
    if game.game_over:
        overlay = pygame.Surface((WIDTH, WIDTH))
        overlay.set_alpha(180)
        overlay.fill((255, 255, 255))
        screen.blit(overlay, (0, 100))
        text = font_large.render("Game Over!", True, (255, 0, 0))
        text_rect = text.get_rect(center=(WIDTH // 2, 300))
        screen.blit(text, text_rect)

        restart_text = font_small.render("Press R to restart", True, (0, 0, 0))
        restart_rect = restart_text.get_rect(center=(WIDTH // 2, 370))
        screen.blit(restart_text, restart_rect)

    elif game.won and not game.continue_after_win:
        overlay = pygame.Surface((WIDTH, WIDTH))
        overlay.set_alpha(180)
        overlay.fill((255, 255, 255))
        screen.blit(overlay, (0, 100))
        text = font_large.render("You Win!", True, (255, 215, 0))
        text_rect = text.get_rect(center=(WIDTH // 2, 300))
        screen.blit(text, text_rect)

        continue_text = font_small.render("Press C to continue", True, (0, 0, 0))
        continue_rect = continue_text.get_rect(center=(WIDTH // 2, 370))
        screen.blit(continue_text, continue_rect)

    # 操作提示
    hint = font_small.render("Arrow keys to move  |  R to restart", True, (255, 255, 255))
    hint_rect = hint.get_rect(center=(WIDTH // 2, HEIGHT - 20))
    screen.blit(hint, hint_rect)

    pygame.display.flip()


def main():
    clock = pygame.time.Clock()
    game = Game2048()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game = Game2048()
                elif event.key == pygame.K_c and game.won and not game.continue_after_win:
                    game.continue_after_win = True
                elif not game.game_over and (not game.won or game.continue_after_win):
                    if event.key == pygame.K_LEFT:
                        game.handle_move("left")
                    elif event.key == pygame.K_RIGHT:
                        game.handle_move("right")
                    elif event.key == pygame.K_UP:
                        game.handle_move("up")
                    elif event.key == pygame.K_DOWN:
                        game.handle_move("down")

        draw_grid(game)
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()