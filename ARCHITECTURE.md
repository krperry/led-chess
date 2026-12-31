# Architecture

The design follows LED Baseball: a few flat files, with the rules apart from
everything else.

| File | Job |
|---|---|
| `rules.py` | all rules of chess, and the notation |
| `brain.py` | how the computer looks ahead |
| `game.py` | games, clocks, draws, puzzles and endings |
| `puzzles.py` | positions with one way to mate |
| `handheld.py` | keys, words and sounds of the original |
| `tables.py` | keys, words and sounds of the new games |
| `main.py` | the menus, options and high scores |
| `tablesounds.py` | sounds that several games share |
| `players.py` | `Turns`, a game with turns; `Play`, the keys and words of one kind of game; `PlayApp`, which starts them |
| `engine.py` | equal steps of time, and the list of events |
| `waves.py`, `sounds.py` | tools for sounds, and this game's sounds |
| `panel.py`, `device.py`, `picture.py` | lights, keys and cases, and this game's pictures |
| `gamemenu.py` | the main menu: games and options by type |
| `shell.py` | menus, speech, settings, sound channels, main loop |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |

`engine.py`, `waves.py`, `panel.py`, `gamemenu.py`, `shell.py`, `players.py`
and `device.py` are the same in all games that have them. Each game has its
own copy, so each stands alone.

## A running game

`App.PLAYS` maps every menu line that starts a game to a `Play` and its
settings. `App.now` is the one that runs. A `Play` holds the rules in
`self.game`. A key goes from `Shell` to `Play.press()`, which calls the rules.
The rules answer with events, and each `on_<event>` method makes sounds and
words. Events never change the rules.

## Rules

The rules were written for this game. `rules.Position` makes and unmakes moves
on a list with a border, and keeps the sum of the men's worth and a number for
each position (Zobrist key).

## How the computer thinks

`brain.Brain` looks ahead with alpha-beta, one move deeper each time, and
follows captures to the end. It counts positions and not time. So the same
seed gives the same game on every computer. Lower levels look less far and add
a little luck.

It thinks on a copy of the position beside the game, so keys and speech go on.

## Puzzles

The program played against itself and kept positions with just one way to
mate. A test tries every move in each of them.

## Time

`update(seconds)` cuts time into steps of a hundredth of a second and calls
`tick()` for each. The rules never look at a clock, a key or a sound device.
So the same presses at the same steps with the same seed always give the same
game.

The main loop uses `time.perf_counter` and never catches up by more than a
tenth of a second. The picture is drawn at most 60 times a second, and only
when something has changed.

## Sound and speech

Each kind of sound has its own channel. A new sound takes the place of the old
one there, and nothing is queued. The channels in `App.ALWAYS` are the game
sounds. All others are for blind players. Each of the two has a switch of its
own. Results are spoken after their sounds. Questions are answered at once.

## Stopping

Losing the window, Escape and F1 stop the game. No time passes there.

## Settings and high scores

They are two JSON files. Each is written to a new file which then replaces the
old one. Values that make no sense are ignored when they are read.

`assets/help.html` is made from README.md and ACCESSIBILITY.md by
`make_help.py`.
