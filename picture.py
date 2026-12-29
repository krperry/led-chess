"""Draws LED Chess: the computer of 1977 with its board, and a big board.
The pieces are simple shapes, made for this game."""
import pygame

from device import AMBER, CYAN, GREY, Device
from handheld import DATA
from panel import BLACK, RED, WHITE, YELLOW
from rules import (BISHOP, KING, KNIGHT, PAWN, QUEEN, ROOK, SQUARES,
                   is_light)
from rules import WHITE as WHITE_SIDE

FOOT = ((22, 88), (78, 88), (70, 76), (30, 76))
SHAPES = {                               # in a square of 100 by 100
    PAWN: [((34, 76), (66, 76), (56, 46), (44, 46))],
    ROOK: [((30, 76), (70, 76), (66, 40), (34, 40)),
           ((26, 40), (74, 40), (74, 18), (62, 18), (62, 28), (55, 28),
            (55, 18), (45, 18), (45, 28), (38, 28), (38, 18), (26, 18))],
    KNIGHT: [((30, 76), (72, 76), (74, 50), (66, 28), (50, 14), (47, 24),
              (28, 42), (22, 54), (30, 60), (46, 50), (34, 66))],
    BISHOP: [((34, 76), (66, 76), (58, 58), (42, 58)),
             ((50, 14), (68, 40), (60, 58), (40, 58), (32, 40))],
    QUEEN: [((30, 76), (70, 76), (82, 28), (64, 48), (50, 18), (36, 48),
             (18, 28))],
    KING: [((32, 76), (68, 76), (78, 44), (62, 34), (50, 46), (38, 34),
            (22, 44)), ((46, 38), (54, 38), (54, 8), (46, 8)),
           ((38, 22), (62, 22), (62, 15), (38, 15))]}
DOTS = {PAWN: ((50, 34, 14),), QUEEN: ((18, 24, 6), (50, 14, 7),
                                       (82, 24, 6))}


class Board(Device):
    CASE, TRIM = (52, 40, 32), (220, 200, 160)

    def piece(self, surface, rect, piece) -> None:
        kind, white = abs(piece), piece > 0
        fill = WHITE if white else (20, 20, 24)
        line = BLACK if white else WHITE
        rect = pygame.Rect(rect)

        def place(point):
            return (rect.x + point[0] * rect.w // 100,
                    rect.y + point[1] * rect.h // 100)
        for shape in (*SHAPES[kind], FOOT):
            points = [place(p) for p in shape]
            pygame.draw.polygon(surface, fill, points)
            pygame.draw.polygon(surface, line, points, 2)
        for x, y, size in DOTS.get(kind, ()):
            pygame.draw.circle(surface, fill, place((x, y)),
                               size * rect.w // 100)
            pygame.draw.circle(surface, line, place((x, y)),
                               size * rect.w // 100, 2)
        if kind == KNIGHT:
            pygame.draw.circle(surface, line, place((48, 32)), 2)
        elif kind == BISHOP:
            pygame.draw.line(surface, line, place((50, 28)), place((50, 46)),
                             2)

    def board(self, surface, left, top, size, p, cursor, near, colors,
              chosen=0, goals=(), last=()) -> None:
        for square in SQUARES:
            file, rank = square % 10 - 1, square // 10 - 2
            if near == WHITE_SIDE:
                x, y = left + file * size, top + (7 - rank) * size
            else:
                x, y = left + (7 - file) * size, top + rank * size
            box = pygame.Rect(x, y, size, size)
            light = is_light(square)
            pygame.draw.rect(surface, colors[light], box)
            if self.contrast:
                pygame.draw.rect(surface, WHITE, box, 1)
            if square in last:
                pygame.draw.rect(surface, AMBER, box, 3)
            if square == chosen:
                pygame.draw.rect(surface, RED, box, 5)
            if p.b[square]:
                self.piece(surface, box, p.b[square])
            if square in goals:
                pygame.draw.circle(surface, CYAN, box.center, size // 8)
            if square == cursor:
                pygame.draw.rect(surface, YELLOW, box.inflate(-6, -6), 4)
        for i in range(8):
            j = i if near == WHITE_SIDE else 7 - i
            self.text(surface, "ABCDEFGH"[j],
                      (left + i * size + size // 2, top + 8 * size + 13), 17)
            self.text(surface, str(8 - j), (
                left - 14, top + i * size + size // 2), 17)

    # ---- the original ----------------------------------------------------
    def handheld(self, surface, p, cursor, digits, check, lost, thinks
                 ) -> None:
        self.body(surface, (90, 140, 1020, 530), (112, 74, 44), radius=14)
        colors = {True: (214, 180, 130), False: (122, 70, 40)}
        if self.contrast:
            colors = {True: (70, 70, 70), False: BLACK}
        self.board(surface, 135, 160, 58, p, cursor, WHITE_SIDE, colors)
        pygame.draw.rect(surface, BLACK, (650, 164, 430, 480),
                         border_radius=8)
        pygame.draw.rect(surface, WHITE if self.contrast else (190, 190,
                         186), (650, 164, 430, 480), 3, border_radius=8)
        self.text(surface, "LED CHESS", (865, 192), 26)
        for x, name, on in ((690, "CHECK", check), (890, "I LOSE", lost)):
            self.lamp(surface, (x, 232), on, RED, 10)
            image = self.font(22).render(name, True, WHITE)
            surface.blit(image, (x + 20, 218))
        blink = not thinks or pygame.time.get_ticks() // 400 % 2
        for i, (x, name) in enumerate(((762, "FROM"), (965, "TO"))):
            pygame.draw.rect(surface, (30, 8, 10), (x - 82, 262, 164, 104))
            part = digits[i * 2:i * 2 + 2] if blink else "  "
            self.segments_at(surface, (x, 312), part, 34, RED)
            self.text(surface, name, (x, 384), 20)
        keys = [("RE", None), ("DM", pygame.K_m), ("CL", pygame.K_DELETE),
                ("EN", pygame.K_RETURN)] + [
            (f"{'ABCDEFGH'[i]}{i + 1}", key)
            for key, i in DATA.items() if key in range(pygame.K_1,
                                                       pygame.K_9)]
        for i, (name, key) in enumerate(keys):
            x, y = 672 + i % 4 * 100, 408 + i // 4 * 76
            self.key(surface, (x, y, 86, 60), name, key,
                     (232, 226, 206) if i > 3 else (200, 90, 50),
                     BLACK if i > 3 else WHITE, 24)

    # ---- the new board ---------------------------------------------------
    def modern(self, surface, p, cursor, near, chosen, goals, last, clock,
               taken) -> None:
        colors = {True: (150, 170, 190), False: (56, 84, 112)}
        if self.contrast:
            colors = {True: (70, 70, 70), False: BLACK}
        self.board(surface, 345, 150, 63, p, cursor, near, colors, chosen,
                   goals, last)
        for side in (near, -near):
            y = 560 if side == near else 240
            name = "WHITE" if side == WHITE_SIDE else "BLACK"
            self.text(surface, name, (1000, y - 40), 26)
            if p.side == side:
                self.lamp(surface, (910, y - 40), True, AMBER, 9)
            if clock:
                left = int(clock[side])
                self.segments_at(surface, (1000, y + 5),
                                 f"{left // 60}:{left % 60:02}", 20, RED)
            for i, kind in enumerate(taken[side]):
                self.piece(surface, (890 + i % 8 * 28,
                                     y + 40 + i // 8 * 28, 30, 30),
                           -kind * side)
        for i, (name, key) in enumerate((
                ("ENTER", pygame.K_RETURN), ("CLEAR", pygame.K_DELETE),
                ("BACK", pygame.K_u), ("EARLIER", pygame.K_PAGEUP),
                ("LATER", pygame.K_PAGEDOWN))):
            self.key(surface, (110, 230 + i * 74, 150, 56), name, key,
                     size=20)
        if p.in_check():
            self.text(surface, "CHECK", (185, 190), 26, RED)

    def question(self, surface, text) -> None:
        self.segments_at(surface, (600, 340), text, 60, RED)
        for x, name, key, color in (
                (400, "L  LIGHT", pygame.K_l, (214, 214, 206)),
                (620, "D  DARK", pygame.K_d, GREY)):
            self.key(surface, (x, 480, 180, 80), name, key, color)


def draw_icon(big: pygame.Surface) -> None:
    for i in range(16):
        x, y = i % 4, i // 4
        pygame.draw.rect(big, ((214, 180, 130), (122, 70, 40))[(x + y) % 2],
                         (x * 256, y * 256, 256, 256))
    for shape in (*SHAPES[KNIGHT], FOOT):
        points = [(62 + x * 9, 50 + y * 9) for x, y in shape]
        pygame.draw.polygon(big, RED, points)
        pygame.draw.polygon(big, BLACK, points, 16)
    pygame.draw.circle(big, BLACK, (62 + 48 * 9, 50 + 32 * 9), 26)
