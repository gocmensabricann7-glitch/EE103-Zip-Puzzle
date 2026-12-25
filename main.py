"""Loopline - a single-path puzzle for EE 103."""
from functools import lru_cache
from math import sin
import pygame as pg
from logic import play, is_solved
from levels import LEVELS

INK = "#1D1B35"
PAPER = "#FFFCF3"
LILAC = "#CEC5FF"
MINT = "#72EDBF"
MUTED = "#BAB7D2"
ORANGE = "#FF7549"
BOARD = pg.Rect(348, 58, 504, 504)
BUTTONS = [pg.Rect(x, 478, w, 46) for x, w in [(38, 102), (150, 126)]]
PICKS = [pg.Rect(348 + i % 5 * 102, 146 + i // 5 * 118, 94, 108)
         for i in range(len(LEVELS))]


@lru_cache(None)
def font(size, bold):
    return pg.font.SysFont("segoeui,dejavusans,arial", size, bold)


def text(value, x, y, size=18, color=INK, center=False, bold=True):
    label = font(size, bold).render(str(value), True, color)
    rect = label.get_rect()
    if center:
        rect.center = x, y
    else:
        rect.midleft = x, y
    screen.blit(label, rect)


def box(rect, color, radius=14):
    pg.draw.rect(screen, color, rect, border_radius=radius)


def locate(pos, n):
    if BOARD.collidepoint(pos):
        x, y = pos
        return (y - BOARD.y) * n // BOARD.h, (x - BOARD.x) * n // BOARD.w


def center(cell, n):
    r, c = cell
    step = BOARD.w / n
    return round(BOARD.x + (c + .5) * step), round(BOARD.y + (r + .5) * step)


def draw_board(level, path, now):
    n = level["size"]
    step = BOARD.w // n
    numbers = level["numbers"]
    hover = locate(pg.mouse.get_pos(), n)
    box(BOARD.inflate(18, 18).move(0, 6), INK, 24)
    box(BOARD.inflate(18, 18), PAPER, 24)
    for r in range(n):
        for c in range(n):
            cell = (r, c)
            pos = center(cell, n)
            tile = pg.Rect(0, 0, step - 4, step - 4)
            tile.center = pos
            color = "#FFE1CC" if cell in path else "#EDE9FA"
            box(tile, "#FFEDBD" if cell == hover else color, min(15, step // 6))
            if cell not in path:
                pg.draw.circle(screen, "#B9B1D2", pos, 4)
    points = [center(cell, n) for cell in path]
    width = step // 5
    for a, b in zip(points, points[1:]):
        pg.draw.line(screen, ORANGE, a, b, width)
    for pos in points:
        pg.draw.circle(screen, ORANGE, pos, width // 2)
    next_cell = next((p for p in numbers if p not in path), None)
    for i, cell in enumerate(numbers):
        x, y = center(cell, n)
        radius = min(step // 3, 42)
        if cell == next_cell:
            ring = radius + 5 + round(2 * sin(now / 240))
            pg.draw.circle(screen, ORANGE, (x, y), ring, 3)
        pg.draw.circle(screen, INK, (x, y), radius)
        text(i + 1, x, y - 1, radius, MINT if cell in path else PAPER, True)
    if path and path[-1] not in numbers:
        pg.draw.circle(screen, INK, points[-1], width // 2 + 3)
        pg.draw.circle(screen, PAPER, points[-1], width // 3)


def sidebar(index, path, seconds, menu, won):
    n = LEVELS[index]["size"]
    box((0, 0, 312, 620), INK, 0)
    logo = [(42, 76), (42, 51), (56, 51), (56, 76), (70, 76), (70, 51)]
    pg.draw.lines(screen, MINT, False, logo, 6)
    for pos in logo:
        pg.draw.circle(screen, MINT, pos, 3)
    text("Loopline", 86, 61, 34, PAPER)
    text("ZIP PUZZLE     /     EE 103", 39, 107, 14, MUTED)
    text(f"LEVEL   {index + 1:02}  /  15", 38, 184, 18, MINT)
    text(f"{n} x {n}", 35, 239, 56, PAPER)
    text(f"{seconds // 60:02}:{seconds % 60:02}", 208, 247, 22, PAPER)
    text(f"{len(path)} of {n*n} cells", 39, 308, 17, PAPER)
    box((39, 332, 235, 9), "#45405E", 4)
    if path:
        box((39, 332, max(6, 235 * len(path) // (n*n)), 9), MINT, 4)
    lines = ["Start at 1. Follow the numbers", "in order. Cover every cell once."]
    if won:
        lines = ["Solved!", "Every cell is connected."]
    for i, line in enumerate(lines):
        text(line, 38, 388 + 27*i, 16, MINT if won else PAPER, bold=won)
    labels = ["Back" if menu else "Levels", "Restart  R"]
    for rect, label in zip(BUTTONS, labels):
        box(rect, MINT if rect.collidepoint(pg.mouse.get_pos()) else LILAC)
        text(label, *rect.center, 16, INK, True)
    text("Backtrack to undo a move.", 39, 562, 15, MUTED, bold=False)


def draw_menu(done, index):
    text("Choose a level", 348, 89, 32)
    for i, rect in enumerate(PICKS):
        color = MINT if i in done else PAPER
        box(rect, ORANGE if rect.collidepoint(pg.mouse.get_pos()) else color)
        if i == index:
            pg.draw.rect(screen, INK, rect, 3, border_radius=14)
        x, y = rect.center
        n = LEVELS[i]["size"]
        text(f"{i+1:02}", x, y-12, 28, INK, True)
        text("Solved" if i in done else f"{n} x {n}", x, y+20, 15, INK, True)
    text(f"{len(done)} / 15 solved this session", 348, 540, 18)


def main():
    global screen
    pg.display.init()
    pg.font.init()
    screen = pg.display.set_mode((900, 620))
    pg.display.set_caption("Loopline  |  Zip Puzzle")
    clock = pg.time.Clock()
    index = 0
    path = []
    done = set()
    menu = dragging = False
    won = None
    elapsed = 0
    while True:
        dt = clock.tick(60)
        now = pg.time.get_ticks()
        if not menu and path and won is None:
            elapsed += dt
        load = None
        if won is not None and now - won >= 1500:
            if index + 1 < len(LEVELS):
                load = index + 1
            else:
                menu = True
                path = []
                elapsed = 0
                won = None
        level = LEVELS[index]
        n = level["size"]
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                return
            if event.type == pg.KEYDOWN and event.key == pg.K_r:
                load = index
            if load is not None or won is not None:
                continue
            if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                menu = not menu
                dragging = False
            if event.type == pg.MOUSEBUTTONUP or event.type == pg.WINDOWFOCUSLOST:
                dragging = False
            click = event.type == pg.MOUSEBUTTONDOWN and event.button == 1
            if click:
                dragging = False
                if BUTTONS[0].collidepoint(event.pos):
                    menu = not menu
                    continue
                if BUTTONS[1].collidepoint(event.pos):
                    load = index
                    continue
                if menu:
                    for i, rect in enumerate(PICKS):
                        if rect.collidepoint(event.pos):
                            load = i
                    continue
            if menu or not (click or (dragging and event.type == pg.MOUSEMOTION)):
                continue
            cell = locate(event.pos, n)
            if cell is None:
                dragging = False
                continue
            # A fast straight drag may cross several tiles in one frame.
            if not click and path:
                r, c = path[-1]
                dr, dc = cell[0] - r, cell[1] - c
                distance = max(abs(dr), abs(dc))
                if distance > 1 and (dr == 0 or dc == 0):
                    for k in range(1, distance):
                        mid = (r + k * dr // distance, c + k * dc // distance)
                        play(path, mid, level)
                        if path[-1] != mid:
                            break
            if not path or cell != path[-1]:
                play(path, cell, level)
            if is_solved(path, level):
                done.add(index)
                won = now
            if click:
                dragging = bool(path and path[-1] == cell)
        if load is not None:
            index = load
            path = []
            elapsed = 0
            menu = dragging = False
            won = None
        screen.fill(LILAC)
        sidebar(index, path, elapsed // 1000, menu, won is not None)
        if menu:
            draw_menu(done, index)
        else:
            draw_board(LEVELS[index], path, now)
            if won is not None:
                box((498, 274, 204, 72), INK, 30)
                text("Solved!", 600, 309, 34, MINT, True)
        pg.display.flip()


if __name__ == "__main__":
    main()
