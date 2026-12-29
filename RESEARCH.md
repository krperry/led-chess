# Research

The original is the Chess Challenger by Fidelity Electronics, sold from 1977.
Its patent explains the keys, the four digits, the two lights and how the men
are shown one by one. Notes by the MAME project tell about the versions: in
the first one letters and numbers were swapped, and there was one level. The
improved version of the same year has the usual names of squares and three
levels. This game follows the improved one.

## Sources

Read in December 2026:

- **Patent:** [US 4,235,442, Electronic board game
  system](https://patents.google.com/patent/US4235442A/en). Its program was
  not used.
- **Versions and keys:** the notes and the [layout in
  MAME](https://github.com/mamedev/mame/blob/master/src/mame/layout/fidel_cc3.lay),
  in the public domain. No program code was used.
- **Rules:** the [Laws of Chess](https://handbook.fide.com/chapter/E012023) by
  FIDE
- **Numbers for the tests:** [perft
  results](https://www.chessprogramming.org/Perft_Results) in the Chess
  Programming Wiki
- **Period:** [Computer History
  Museum](https://www.computerhistory.org/chess/art-431f6863de20b/)

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Keys | RE, DM, CL, EN, and A1 to H8, each for a letter and a number | patent, MAME |
| Digits | four, under FROM and TO | patent, MAME |
| Lights | CHECK for your king, and I LOSE | patent, MAME |
| Men on the board | EN shows them one by one: 2 pawn, 4 knight, 6 bishop, 8 rook, A queen, C king, and E for yours | patent |
| Double move | for castling | patent |
| Levels | three in the improved version | MAME |
| Sound | none | MAME |
| Colour | the example in the patent begins with your pawn | patent |

## Guesses and choices

- How strong each level is, and how long the computer thinks. Here it needs
  less than a second.
- The colours of the case, and the exact place of the board beside the keys.
- What the handheld did with illegal moves. Here they are refused, with a
  reason.
- Castling can also be typed as one move of the king.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- The men move by themselves in the picture. On the old board people moved
  them by hand.
- Arrows, spoken squares and moves, and the questions
- Space to choose a square

Checkmate, stalemate, castling, taking in passing and all four new pieces
follow the Laws of Chess.

Three times the same position, or 50 moves of each side without a capture or a
pawn move, is a draw if somebody claims it. The computer always claims. Five
times, or 75 moves, ends the game at once, as FIDE says.

Too few men means: kings alone, with one knight or bishop, or with bishops on
squares of one colour.

Other positions that can never be won are not found by the program.

If your time is up and the other side has only its king, the game is a draw.
FIDE asks if any mate is possible, which is a little more.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
