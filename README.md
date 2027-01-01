# LED Chess

Chess for blind and sighted players. The original game plays like Fidelity's
Chess Challenger of 1977, the first chess computer for the home: a wooden box
with a board, twelve keys, four red digits and two lights. You can play it
entirely by ear, and both kinds of player play the same game by the same
rules.

The extended games have eight levels, clocks, two players, replay, puzzles and
endings.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-chess/releases/latest) and run it. You
do not need Python or an administrator password. The installer is not signed,
so Windows may warn about it. If there is no release yet, run it from the
source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like the Chess Challenger by Fidelity of 1977, in its improved form
with three levels. You have white and begin.

Type a move with four keys: letter and number of the square your piece leaves,
and of the square where it goes. So E 2 E 4 moves the pawn before your king.
Enter plays it, and Delete clears.

The digits under FROM and TO show your move, and later the move of the
computer. One light says CHECK when your king is attacked, and the other says
I LOSE when you have won.

On the handheld the letter A and the number 1 are the same key, B and 2 too,
and so on to H and 8. That works here as well.

Arrow keys look at the board, square by square. You can also move without
typing. Press Space on your piece to pick it up, go to another square with the
arrows, and press Space to put it down. That plays the move, without Enter. If
the move is not possible, you hear why and are back where the piece stands.
Space on the same square puts the piece back.

Control with an arrow key goes to the end of the row or column. Home and End go
to the top left and bottom left corners, and Control with Home and End to the
top right and bottom right corners. The top is where Up Arrow leads, for
white and for black.

To castle, move the king two squares, like E 1 G 1. M is the key for a double
move: after it you type the king's move, Enter, and then the rook's move and
Enter.

Enter alone goes through all men on the board, one by one. The digits show the
square and a sign: 2 pawn, 4 knight, 6 bishop, 8 rook, A queen, C king. An E
before it means that it is yours.

A pawn at the other end becomes a queen. The handheld made no sound, so here
you only hear sounds that help blind players.

| Key | What it does |
|---|---|
| Arrow keys | Look at the squares |
| Control with an arrow key | Go to the end of the row or column |
| Home and End | The top left corner, and the bottom left corner |
| Control with Home and End | The top right corner, and the bottom right corner |
| A to H and 1 to 8 | Type a move, such as E 2 E 4 |
| Space | Pick up a piece, and on another square put it down |
| Enter | Play the move that is typed |
| Delete or Minus | Clear what is typed |
| W | Who moves, and what is typed |
| L | The last move |
| P and O | Your men, and the other side's men |
| T | The men that were taken |
| K | Both kings, and check |
| Enter alone | Go through all men on the board |
| M | Double move, for castling |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Level of play:** 1; 2; 3. At first 1. In the original: 1 to 3, as on the
  improved handheld.
- **Names of the files:** letters; Anna, Bella, Cesar. At first letters.
  Letters, or the names Anna, Bella, Cesar, David, Eva, Felix, Gustav and
  Hector, as blind players often say.
- **Computer speed:** slow; regular; fast. At first regular. The pause before
  the computer thinks.

### The extended games

- **Chess:** against the computer, with all options
- **Two players:** two people at one keyboard, and the board turns around

Options:

- **Computer's level:** 1; 2; 3; 4; 5; 6; 7; 8. At first 2. In the new games:
  1 is the easiest, 8 the hardest.
- **Your colour:** white; black; by chance. At first white. White begins.
- **Clock:** none; 5 minutes; 10 minutes; 3 minutes and 2 seconds a move; 15
  minutes and 10 seconds a move. At first none. Time for all moves of one
  side.
- **Taking back:** allowed; not allowed. At first allowed. A game with a move
  taken back is not a high score.
- **Show moves:** on or off. At first off. The picture marks where the piece
  under the cursor can go. V tells it at any time.
- **Names of the files:** letters; Anna, Bella, Cesar. At first letters.
  Letters, or the names Anna, Bella, Cesar, David, Eva, Felix, Gustav and
  Hector, as blind players often say.
- **Computer speed:** slow; regular; fast. At first regular. The pause before
  the computer thinks.
- **Practice:** Mate in one; Mate in two; Mate with a queen; Mate with a rook;
  Mate with two rooks; Light or dark.

## How to play the extended games

Chess by the rules of FIDE. You type and choose moves as in the original: four
keys and Enter, or the arrows, with Space to pick a piece up and Space to put
it down. A pawn at the other end asks for its new piece.

The computer has eight levels. 1 is for beginners. 8 may think for ten seconds
or more. You can choose your colour and a clock.

V tells where the piece under the cursor can go. I tells who attacks this
square. L tells the last move, and N all moves in short notation.

U takes your last move back, if the option allows it. Then the game does not
count for the high scores. Page Up and Page Down go back and forward in the
game, and the arrows look at that board.

Checkmate wins. Stalemate, or too few men to mate, is a draw. If the same
board comes for the third time, or 50 moves go by without a capture or a pawn
move, J claims a draw. After five times or 75 moves the game ends by itself.

Q pressed twice resigns. X saves the game as a PGN file, which other chess
programs can read. The option Names of the files says Anna, Bella, Cesar and
so on, which are easy to tell apart.

In the puzzles you mate in one or two moves; H shows the move. In the endings
you mate a lonely king within 50 moves.

| Key | What it does |
|---|---|
| Arrow keys | Look at the squares |
| Control with an arrow key | Go to the end of the row or column |
| Home and End | The top left corner, and the bottom left corner |
| Control with Home and End | The top right corner, and the bottom right corner |
| A to H and 1 to 8 | Type a move, such as E 2 E 4 |
| Space | Pick up a piece, and on another square put it down |
| Enter | Play the move that is typed |
| Delete or Minus | Clear what is typed |
| W | Who moves, and what is typed |
| L | The last move |
| P and O | Your men, and the other side's men |
| T | The men that were taken |
| K | Both kings, and check |
| V | Where this piece can go |
| I | Who attacks this square |
| U | Take back |
| N | All moves in short notation |
| Page Up and Page Down | Go through the game |
| J | Claim a draw |
| Q, twice | Resign |
| X | Save the game as a PGN file |
| 1 to 4 | New piece for a pawn: queen, rook, bishop, knight |
| H | In the puzzles: show the move |

## Practice

Practice is in Options, when Game type is extended.

- **Mate in one:** five puzzles
- **Mate in two:** five puzzles
- **Mate with a queen:** a lonely king and 50 moves
- **Mate with a rook:** the same with a rook
- **Mate with two rooks:** the same with two rooks
- **Light or dark:** ten questions about the colours of squares

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Look at the squares. |
| A | Pick up a piece, and on another square put it down. |
| B | Clear what is typed. |
| X | Your men. |
| Y | The other side's men. |
| Left bumper | Who moves, and what is typed. |
| Right bumper | The last move. |
| Left trigger | Both kings, and check. |
| Right trigger | Play the move that is typed. |
| Right stick, left and right | Choose a character. Press the stick to type it. Type a move, such as E 2 E 4. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The top left corner; The bottom left corner; The men that were taken; Double move, for castling. |

### Chess, Two players, Mate in one, Mate in two, Mate with a queen, Mate with a rook, Mate with two rooks

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Look at the squares. |
| A | Pick up a piece, and on another square put it down. |
| B | Take back. |
| X | Your men. |
| Y | The other side's men. |
| Left bumper | Who moves, and what is typed. |
| Right bumper | The last move. |
| Left trigger | Both kings, and check. |
| Right trigger | Where this piece can go. |
| Right stick, left and right | Choose a character. Press the stick to type it. Type a move, such as E 2 E 4. New piece for a pawn: queen, rook, bishop, knight. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The top left corner; The bottom left corner; Play the move that is typed; Clear what is typed; The men that were taken; Who attacks this square; All moves in short notation; Back through the game; Forward through the game; Claim a draw; Resign; Save the game as a PGN file; In the puzzles: show the move. |

### The new games

| Control | What it does |
| --- | --- |
| A | In the practice of squares: light. |
| B | Dark. |
| Y | The question again. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Chess`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game. The
  handheld made none, so in the original game there are none.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDChessSetup-<version>.exe` with Inno Setup 6. If Inno Setup is
not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `rules.py`: all rules of chess, and the notation
- `brain.py`: how the computer looks ahead
- `game.py`: games, clocks, draws, puzzles and endings
- `puzzles.py`: positions with one way to mate
- `handheld.py`: keys, words and sounds of the original
- `tables.py`: keys, words and sounds of the new games
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Chess is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Fidelity, and contains no
part of its programs, manuals or artwork.
