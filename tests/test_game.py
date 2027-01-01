"""Whole games, clocks, draws and practice, and all of it with keys."""
import datetime
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from game import ENDINGS, Chess, Ending, Puzzles
from main import App
from players import OVER, Turns
from rules import BLACK, START, WHITE, Position, name_of, square_of


@pytest.fixture(autouse=True)
def at_once(monkeypatch):
    monkeypatch.setattr(Turns, "AT_ONCE", True)


def m(text, new=0):
    return square_of(text[:2]), square_of(text[2:]), new


def play(game, *moves):
    for move in moves:
        assert game.play(m(move))


def wait(game):
    for _ in range(300):
        if not game.moving:
            return
        game.update(0.1)
    raise AssertionError("it does not end")


def test_the_shortest_mate():
    game = Chess(human=0)
    play(game, "f2f3", "e7e5", "g2g4", "d8h4")
    assert game.state == OVER and game.result == "0-1"
    assert game.reason == "checkmate"
    assert game.moves_text() == "1. f3 e5 2. g4 Qh4#"
    assert not game.play(m("a2a3"))


def test_illegal_moves_change_nothing():
    game = Chess(human=0)
    for move in ("e2e5", "e7e5", "e1e2", "d1d3", "e4e5"):
        assert not game.play(m(move))
    assert game.p.text() == START


def test_stalemate():
    game = Chess(human=0, start="7k/5K2/8/8/8/8/8/6Q1 w - - 0 1")
    play(game, "g1g6")
    assert game.reason == "stalemate" and game.result == "1/2-1/2"


def test_repetition():
    game = Chess(human=0)
    assert not game.claim()
    for _ in range(2):
        play(game, "g1f3", "g8f6", "f3g1", "f6g8")
    assert game.times == 3 and game.state != OVER    # it must be claimed
    copy = Chess(human=0)
    for _ in range(4):
        play(copy, "g1f3", "g8f6", "f3g1", "f6g8")
    assert copy.state == OVER and "five" in copy.reason
    assert game.claim() and game.result == "1/2-1/2"


def test_quiet_moves():
    game = Chess(human=0, start="4k3/8/8/8/8/8/4R3/4K3 w - - 99 80")
    assert not game.claim()
    play(game, "e2d2")
    assert game.claim() and "50" in game.reason
    game = Chess(human=0, start="4k3/8/8/8/8/8/4R3/4K3 w - - 149 80")
    play(game, "e2d2")
    assert game.state == OVER and "75" in game.reason


def test_the_computer_answers():
    game = Chess(seed=4)
    play(game, "e2e4")
    assert game.moving and not game.play(m("d2d4"))
    wait(game)
    assert len(game.record) == 2 and game.side == WHITE
    game = Chess(seed=4, human=BLACK)
    wait(game)
    assert len(game.record) == 1 and game.side == BLACK


def test_taking_back():
    game = Chess(seed=4)
    assert not game.undo()
    play(game, "e2e4")
    wait(game)
    assert game.undo() and game.p.text() == START and not game.record
    play(game, "d2d4")


@pytest.mark.parametrize("level", [1, 2])
def test_whole_games_against_a_random_player(level):
    for seed in range(4):
        game, dice = Chess(seed, level), random.Random(seed)
        for _ in range(3000):
            if game.state == OVER:
                break
            if game.moving:
                game.update(0.5)
            else:
                game.play(dice.choice(game.legal))
        assert game.state == OVER and game.result != "1-0"
        assert game.at(len(game.record)).text() == game.p.text()
        taken = len(game.taken(WHITE)) + len(game.taken(BLACK))
        assert taken + sum(1 for s in game.p.b if 0 < abs(s) < 7) == 32


def test_the_clock():
    game = Chess(human=0, clock=60, bonus=2)
    game.update(30)
    assert game.clock[WHITE] == 60               # it starts with a move
    play(game, "e2e4")
    assert game.clock[WHITE] == 62
    game.update(20)
    assert round(game.clock[BLACK]) == 40
    play(game, "e7e5")
    game.update(61.9)
    assert game.state != OVER
    game.update(0.2)
    assert game.state == OVER and game.result == "0-1"
    assert ("time left", WHITE, 10) in game.events
    # time is up, but a king alone cannot win
    game = Chess(human=0, clock=60,
                 start="4k3/8/8/8/8/8/P7/4K3 w - - 0 1")
    play(game, "a2a4", "e8e7")
    game.update(70)
    assert game.result == "1/2-1/2"


def test_pgn():
    game = Chess(human=0)
    play(game, "f2f3", "e7e5", "g2g4", "d8h4")
    text = game.pgn("Player", "LED Chess level 2", datetime.date(1977, 3, 1))
    assert '[Date "1977.03.01"]' in text and '[Result "0-1"]' in text
    assert text.endswith("\n1. f3 e5 2. g4 Qh4# 0-1\n")
    assert max(map(len, text.splitlines())) < 80


@pytest.mark.parametrize("kind", ENDINGS)
def test_endings_can_be_won(kind):
    """The search of the game mates from both sides of the board."""
    from brain import Brain, Level
    for seed in range(2):
        game = Ending(kind, seed)
        for _ in range(400):
            if game.state == OVER:
                break
            if game.moving:
                game.update(0.5)
            else:
                game.play(Brain(Position(game.p.text()), Level(
                    6, 12000, 0), 0, {k: 1 for k in game.keys}).choose())
        assert game.reason == "checkmate" and game.result == "1-0"


@pytest.mark.parametrize("moves", [1, 2])
def test_puzzles(moves):
    game = Puzzles(moves, 3, 4)
    wrong = next(x for x in game.legal if x != game.answer_)
    assert not game.play(wrong) and not game.record
    for _ in range(200):
        if game.state == OVER:
            break
        if game.moving:
            game.update(0.5)
            continue
        left = game.need - len(game.record) // 2
        game.play(next(x for x in game.legal if game.mates(x, left)))
    assert game.state == OVER and game.solved == 2


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "original")
    return app


def write(app, text):
    for letter in text:
        app.key(getattr(pygame, f"K_{letter}"))
    app.key(pygame.K_RETURN)


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 1, 0.05)
    app.draw()
    for key in (pygame.K_UP, pygame.K_SPACE, pygame.K_RETURN, pygame.K_l,
                pygame.K_h, pygame.K_PAGEUP):
        app.key(key)
    write(app, "e2e4")
    app.draw()
    run_for(app, 2, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game"


def test_a_move_of_the_original(app):
    app.start_play("The original game", 3)
    run_for(app, 1)
    app.key(pygame.K_e), app.key(pygame.K_2)
    assert app.spoken[-1] == "From e2, your pawn."
    assert app.now.digits() == "E2  "
    # the letter D and the number 4 are the same key
    app.key(pygame.K_5), app.key(pygame.K_d)
    assert app.spoken[-1] == "To e4. Enter plays."
    app.key(pygame.K_a)
    assert "Delete clears" in app.spoken[-1]
    app.key(pygame.K_RETURN)
    assert app.now.digits() == "E2E4"
    run_for(app, 4, 0.05)
    assert app.spoken[-1].startswith("Pawn e2 to e4.")
    assert len(app.game.record) == 2
    start, to, _ = app.game.record[-1][0]
    assert app.now.digits() == (name_of(start) + name_of(to)).upper()
    assert not any(sound[0] == "arcade" for sound in app.played)


def test_the_original_shows_all_men(app):
    app.start_play("The original game", 3)
    signs = []
    for _ in range(32):
        app.key(pygame.K_RETURN)
        signs.append(app.now.digits())
    assert signs[:8] == ["A1E8", "B1E4", "C1E6", "D1EA", "E1EC", "F1E6",
                         "G1E4", "H1E8"]
    assert signs[8] == "A2E2" and signs[-1] == "H8 8"
    assert app.spoken[-1] == "h8, computer's rook."


def test_the_double_move(app):
    app.start_play("The original game", 3)
    for text in ("4k3/8/8/8/8/8/8/R3K2R w KQ - 0 1",):
        app.now.game = app.game = Chess(1, start=text)
    app.key(pygame.K_m)
    write(app, "e1c1")
    assert "rook" in app.spoken[-1] and not app.game.record
    write(app, "a1d1")
    assert app.game.record[0][1] == "O-O-O"


def test_check_and_i_lose(app):
    app.start_play("The original game", 3)
    app.now.game = app.game = Chess(
        1, start="6k1/5ppp/8/8/8/8/8/K3R3 w - - 0 1")
    write(app, "e1e8")
    run_for(app, 3)
    assert "Checkmate. You win." in app.spoken[-1]
    assert app.records["original"] == 1
    app.draw()


def test_choosing_with_the_arrows(app):
    app.set_option("Game type", "extended")
    app.start_play("Two players", 3)
    run_for(app, 1)
    app.key(pygame.K_UP)
    assert app.spoken[-1] == "e2, white pawn."
    app.key(pygame.K_v)
    assert app.spoken[-1] == "It can go to e3, e4."
    app.key(pygame.K_SPACE)
    app.key(pygame.K_UP), app.key(pygame.K_UP)
    app.key(pygame.K_SPACE)                      # no Enter
    assert app.game.record[0][1] == "e4"
    # now black is at the bottom, and Up goes to lower numbers
    app.key(pygame.K_UP)
    assert app.spoken[-1].endswith("e3, empty.")
    app.key(pygame.K_i)
    assert "White: pawn d2, pawn f2." in app.spoken[-1]
    app.draw()


def test_reasons_and_names(app):
    app.set_option("Game type", "extended")
    app.start_play("Two players", 3)
    write(app, "e2e5")
    run_for(app, 1)
    assert "The pawn cannot go from e2 to e5." in app.spoken[-1]
    write(app, "e4e5")
    run_for(app, 1)
    assert "No white piece on e4." in app.spoken[-1]
    app.set_option("Names of the files", "Anna, Bella, Cesar")
    write(app, "b1c3")
    run_for(app, 1)
    assert "Knight Bella 1 to Cesar 3." in app.spoken[-1]


def test_a_new_piece_is_asked(app):
    app.set_option("Game type", "extended")
    app.start_play("Two players", 3)
    app.now.game = app.game = Chess(
        human=0, start="7k/P7/8/8/8/8/8/K7 w - - 0 1")
    write(app, "a7a8")
    assert "1 queen" in app.spoken[-1] and not app.game.record
    app.key(pygame.K_4)
    assert app.game.record[0][1] == "a8=N"


def test_replay_does_not_change_the_game(app):
    app.set_option("Game type", "extended")
    app.start_play("Two players", 3)
    write(app, "e2e4"), write(app, "e7e5")
    now = app.game.p.text()
    app.key(pygame.K_PAGEUP), app.key(pygame.K_PAGEUP)
    assert app.spoken[-1] == "The start."
    assert "pawns a2, b2, c2, d2, e2" in app.now.men_text(WHITE)
    app.draw()
    app.key(pygame.K_PAGEDOWN)
    assert app.spoken[-1] == "1, white: e4."
    app.key(pygame.K_RETURN)
    assert app.now.seen < 0 and app.game.p.text() == now


def test_saving_a_game_has_no_names(app):
    app.set_option("Game type", "extended")
    app.start_play("Chess", 3)
    write(app, "e2e4")
    run_for(app, 3)
    app.key(pygame.K_x)
    path, = (app.folder / "games").glob("*.pgn")
    text = path.read_text("ascii")
    assert '[White "Player"]' in text and "1. e4" in text


def test_a_game_with_help_is_not_kept(app):
    app.set_option("Game type", "extended")
    app.start_play("Chess", 3)
    write(app, "e2e4")
    run_for(app, 3)
    app.key(pygame.K_u)
    run_for(app, 1)
    assert "Taken back" in app.spoken[-1]
    app.game.finish(WHITE, "checkmate")
    run_for(app, 2)
    assert "modern" not in app.records


def test_the_picture_and_the_words_show_the_same_men(app):
    app.set_option("Game type", "extended")
    app.start_play("Two players", 3)
    dice = random.Random(2)
    for _ in range(30):
        app.game.play(dice.choice(app.game.legal))
    for side in (WHITE, BLACK):
        text = app.now.men_text(side)
        for square in range(21, 99):
            piece = app.game.p.b[square]
            if 0 < piece * side < 7:
                assert name_of(square) in text


# ---- Space picks up and puts down ----------------------------------------
def carry(app, start, to):
    app.now.cursor = start
    app.key(pygame.K_SPACE)
    app.now.cursor = to
    app.key(pygame.K_SPACE)


@pytest.mark.parametrize("kind, line", [
    ("original", "The original game"), ("extended", "Chess"),
    ("extended", "Two players")])
def test_space_plays_and_a_wrong_move_goes_back(app, kind, line):
    app.set_option("Game type", kind)
    app.start_play(line, 3)
    run_for(app, 1)
    carry(app, 35, 65)                           # e2 to e5
    assert not app.game.record and app.now.typed == []
    assert app.now.cursor == 35
    run_for(app, 1)
    assert app.spoken[-1].endswith(
        "The pawn cannot go from e2 to e5. Back on e2.")
    carry(app, 35, 55)
    assert app.game.record[0][1] == "e4"


def test_a_typed_wrong_move_leaves_the_focus(app):
    app.start_play("The original game", 3)
    app.now.cursor = 21
    write(app, "e2e5")
    run_for(app, 1)
    assert app.now.cursor == 21 and "Back on" not in app.spoken[-1]


def test_space_needs_a_piece_of_yours_and_puts_back(app):
    app.start_play("The original game", 3)
    for square, name in ((55, "e4"), (85, "e7")):
        app.now.cursor = square
        app.key(pygame.K_SPACE)
        assert app.spoken[-1] == f"No white piece on {name}."
        assert app.now.typed == []
    app.now.cursor = 35
    app.key(pygame.K_SPACE)
    assert app.spoken[-1] == "From e2, your pawn."
    app.key(pygame.K_SPACE)
    assert app.spoken[-1] == "Put back." and app.now.typed == []


def test_castling_with_a_double_move_and_space(app):
    app.start_play("The original game", 3)
    app.now.game = app.game = Chess(start="4k3/8/8/8/8/8/8/4K2R w K - 0 1")
    app.key(pygame.K_m)
    carry(app, 25, 27)
    assert app.spoken[-1] == "Now the rook's move."
    carry(app, 28, 26)
    assert app.game.record[0][1].startswith("O-O")


def test_a_new_piece_with_space(app):
    app.set_option("Game type", "extended")
    app.start_play("Two players", 3)
    app.now.game = app.game = Chess(
        human=0, start="7k/P7/8/8/8/8/8/K7 w - - 0 1")
    carry(app, 81, 91)
    assert app.spoken[-1].startswith("New piece:")
    app.key(pygame.K_2)
    assert app.game.record[0][1].startswith("a8=R")


def test_space_in_the_puzzles_and_the_past(app):
    app.start_play("Mate in one", 3)
    run_for(app, 1)
    game = app.game
    wrong = next(m for m in game.legal if not game.mates(m, 1) and not m[2])
    carry(app, *wrong[:2])
    assert game.tries == 1 and app.now.cursor == wrong[0]
    run_for(app, 1)
    assert "Back on" in app.spoken[-1]
    app.set_option("Game type", "extended")
    app.start_play("Two players", 3)
    write(app, "e2e4")
    app.key(pygame.K_PAGEUP)
    carry(app, 85, 65)
    assert len(app.game.record) == 1 and "the past" in app.spoken[-1]


def hold(monkeypatch, control: bool) -> None:
    monkeypatch.setattr(pygame.key, "get_mods",
                        lambda: pygame.KMOD_LCTRL if control else 0)


def test_far_jumps(app, monkeypatch):
    app.set_option("Game type", "extended")
    app.start_play("Two players", 3)
    run_for(app, 1)

    def go(key, control=False):
        hold(monkeypatch, control)
        app.key(key)
        return app.spoken[-1].split(",")[0]
    assert go(pygame.K_UP, True) == "e8"
    assert go(pygame.K_LEFT, True) == "a8"
    assert go(pygame.K_DOWN, True) == "a1"
    assert go(pygame.K_RIGHT, True) == "h1"
    assert go(pygame.K_HOME) == "a8"
    assert go(pygame.K_END) == "a1"
    assert go(pygame.K_HOME, True) == "h8"
    assert go(pygame.K_END, True) == "h1"
    before = len(heard(app, "edge"))
    assert go(pygame.K_END, True) == "h1"        # it is there already
    assert len(heard(app, "edge")) == before + 1
    assert go(pygame.K_UP) == "h2"               # one step without Control
    write(app, "e2e4")
    assert app.game.record[0][1] == "e4"
    run_for(app, 1)
    # now black is at the bottom
    assert go(pygame.K_HOME) == "h1"
    assert go(pygame.K_END) == "h8"
    assert go(pygame.K_HOME, True) == "a1"
    assert go(pygame.K_END, True) == "a8"
