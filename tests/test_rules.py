"""The rules of chess, and the computer's search."""
import random

import pytest

import puzzles
from brain import LEVELS, MATE, Brain
from rules import (BLACK, SQUARES, START, WHITE, Position, is_light, name_of,
                   perft, square_of)

KIWI = "r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq -" \
       " 0 1"


# Numbers that many programs agree on, from the Chess Programming Wiki
@pytest.mark.parametrize("text, counts", [
    (START, (20, 400, 8902)), (KIWI, (48, 2039, 97862)),
    ("8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1", (14, 191, 2812, 43238)),
    ("r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1",
     (6, 264, 9467)),
    ("rnbq1k1r/pp1Pbppp/2p5/8/2B5/8/PPP1NnPP/RNBQK2R w KQ - 1 8",
     (44, 1486, 62379)),
    ("r4rk1/1pp1qppp/p1np1n2/2b1p1B1/2B1P1b1/P1NP1N2/1PP1QPPP/R4RK1 w - -"
     " 0 10", (46, 2079, 89890))])
def test_the_number_of_ways_to_move(text, counts):
    p = Position(text)
    for depth, count in enumerate(counts, 1):
        assert perft(p, depth) == count
    assert p.text() == text


def names(p, start):
    return {name_of(m[1]) for m in p.moves() if name_of(m[0]) == start}


def test_making_and_unmaking_keeps_everything():
    for seed in range(12):
        p, dice = Position(KIWI if seed % 2 else START), random.Random(seed)
        texts = []
        for _ in range(80):
            moves = p.moves()
            if not moves:
                break
            texts.append((p.text(), p.key, p.score, p.big))
            p.make(dice.choice(moves))
            fresh = Position(p.text())
            assert (fresh.key, fresh.score, fresh.big, fresh.kings) == (
                p.key, p.score, p.big, p.kings)
        while texts:
            p.unmake()
            assert (p.text(), p.key, p.score, p.big) == texts.pop()


@pytest.mark.parametrize("text, goals", [
    ("4k3/8/8/8/8/8/8/R3K2R w KQ - 0 1", {"g1", "c1"}),
    ("4k3/8/8/8/8/8/8/R3K2R w Q - 0 1", {"c1"}),
    ("4kr2/8/8/8/8/8/8/R3K2R w KQ - 0 1", {"c1"}),       # over check
    ("4k1r1/8/8/8/8/8/8/R3K2R w KQ - 0 1", {"c1"}),      # into check
    ("4r1k1/8/8/8/8/8/8/R3K2R w KQ - 0 1", set()),       # out of check
    ("1r2k3/8/8/8/8/8/8/R3K2R w KQ - 0 1", {"g1", "c1"}),    # b1 is fine
    ("4k3/8/8/8/8/8/8/RN2K1NR w KQ - 0 1", set())])
def test_castling(text, goals):
    assert names(Position(text), "e1") & {"g1", "c1"} == goals


def test_castling_moves_the_rook_and_a_taken_rook_ends_it():
    p = Position("r3k2r/8/8/8/8/8/8/R3K2R w KQkq - 0 1")
    p.make((square_of("e1"), square_of("g1"), 0))
    assert p.text().startswith("r3k2r/8/8/8/8/8/8/R4RK1 b kq")
    p = Position("r3k2r/8/8/8/8/8/8/R3K2R w KQkq - 0 1")
    p.make((square_of("h1"), square_of("h8"), 0))
    assert p.text().split()[2] == "Qq"


def test_taking_in_passing():
    p = Position("4k3/8/8/8/3p4/8/4P3/4K3 w - - 0 1")
    p.make((square_of("e2"), square_of("e4"), 0))
    assert names(p, "d4") == {"d3", "e3"}
    p.make((square_of("d4"), square_of("e3"), 0))
    assert p.b[square_of("e4")] == 0
    # both pawns leave the row, and the king would be attacked
    p = Position("8/8/8/K2pP2r/8/8/8/4k3 w - d6 0 1")
    assert "d6" not in names(p, "e5")


def test_pinned_men_and_check():
    p = Position("4r1k1/8/8/8/8/8/4N3/4K3 w - - 0 1")
    assert names(p, "e2") == set()
    p = Position("4r1k1/8/8/8/8/3B4/8/4K3 w - - 0 1")
    assert names(p, "d3") == {"e2", "e4"}


def test_promotion():
    p = Position("3r4/4P3/8/8/8/8/8/k3K3 w - - 0 1")
    assert len(p.moves()) - len([m for m in p.moves() if not m[2]]) == 8


@pytest.mark.parametrize("text, end", [
    ("8/8/4k3/8/8/4K3/8/8 w - - 0 1", True),
    ("8/8/4k3/8/8/4KN2/8/8 w - - 0 1", True),
    ("8/8/4kb2/8/8/4KB2/8/8 w - - 0 1", False),
    ("8/8/4kb2/8/8/4K1B1/8/8 w - - 0 1", True),
    ("8/8/4kn2/8/8/4KN2/8/8 w - - 0 1", False),
    ("8/8/4k3/8/8/4KP2/8/8 w - - 0 1", False)])
def test_too_few_men(text, end):
    assert Position(text).too_few() == end


def test_notation():
    def san(text, start, to, new=0):
        return Position(text).san((square_of(start), square_of(to), new))
    assert san(START, "g1", "f3") == "Nf3"
    assert san(KIWI, "e1", "g1") == "O-O"
    assert san(KIWI, "e5", "g6") == "Nxg6"
    assert san(KIWI, "d5", "e6") == "dxe6"
    rooks = "4k3/8/8/R7/8/8/8/R3K2R w - - 0 1"
    assert san(rooks, "a1", "a3") == "R1a3"
    assert san("4k3/8/8/8/8/K7/8/R6R w - - 0 1", "a1", "d1") == "Rad1"
    assert san("7k/4P3/8/8/8/8/8/K7 w - - 0 1", "e7", "e8", 5) == "e8=Q+"
    assert san("6k1/5ppp/8/8/8/8/8/K3R3 w - - 0 1", "e1", "e8") == "Re8#"


def test_colours_of_squares():
    assert not is_light(square_of("a1")) and is_light(square_of("h1"))
    assert sum(is_light(s) for s in SQUARES) == 32


# ---- the computer ----------------------------------------------------------
def test_it_finds_a_mate_and_takes_what_hangs():
    # a well-known test position (Win at Chess, number 1)
    p = Position("2rr3k/pp3pp1/1nnqbN1p/3pN3/2pP4/2P3Q1/PPB4P/R4RK1 w - -"
                 " 0 1")
    brain = Brain(p, LEVELS[2])
    assert p.san(brain.choose()) == "Qg6" and brain.score > MATE - 100
    p = Position("4k3/8/8/3q4/8/2N5/8/4K3 w - - 0 1")
    for level in LEVELS:
        assert name_of(Brain(p, level).choose()[1]) == "d5"


def test_it_leaves_the_position_as_it_was():
    p = Position(KIWI)
    for level in LEVELS[:5]:
        Brain(p, level._replace(nodes=3000)).choose()
        assert p.text() == KIWI and p.key == Position(KIWI).key


def test_the_same_seed_gives_the_same_move():
    moves = {Brain(Position(KIWI), LEVELS[3], 5).choose() for _ in range(3)}
    assert len(moves) == 1


def test_it_plays_both_colours_alike():
    """A board turned around is worth the same."""
    text = "r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R"
    turned = "/".join(row.swapcase() for row in reversed(text.split("/")))
    white = Brain(Position(f"{text} w - - 0 1"), LEVELS[0]).value()
    black = Brain(Position(f"{turned} b - - 0 1"), LEVELS[0]).value()
    assert white == black


def test_a_higher_level_wins_more():
    """Level 3 against level 1. The other levels only look farther."""
    points = 0
    for seed in range(6):
        p, dice = Position(), random.Random(seed)
        strong = WHITE if seed % 2 else BLACK
        seen = {}
        for ply in range(160):
            moves = p.moves()
            if not moves or p.half >= 100 or seen.get(p.key, 0) > 1:
                break
            seen[p.key] = seen.get(p.key, 0) + 1
            level = LEVELS[2 if p.side == strong else 0]
            move = dice.choice(moves) if ply < 4 else Brain(
                Position(p.text()), level, ply, dict(seen)).choose()
            p.make(move)
        if not p.moves() and p.in_check():
            points += 1 if p.side != strong else -1
        else:
            points += (p.score * strong > 200) - (p.score * strong < -200)
    assert points >= 3


@pytest.mark.parametrize("pool, need", [(puzzles.ONE, 1),
                                        (puzzles.TWO, 2)])
def test_each_puzzle_has_one_answer(pool, need):
    def mates(p, move, need):
        p.make(move)
        replies = p.moves()
        good = p.in_check() if not replies else need > 1
        for reply in replies if need > 1 else ():
            p.make(reply)
            good = good and any(mates(p, m, need - 1) for m in p.moves())
            p.unmake()
            if not good:
                break
        p.unmake()
        return good
    assert len(set(pool)) == len(pool) >= 15
    for text in pool:
        p = Position(text)
        assert sum(mates(p, m, need) for m in p.moves()) == 1
        if need == 2:
            assert not any(mates(p, m, 1) for m in p.moves())
