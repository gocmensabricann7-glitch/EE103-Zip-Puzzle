# Loopline

An EE 103 Zip puzzle in Python and Pygame. The 15 boards grow from 3 × 3 to 8 × 8.

![Level 6 in progress](preview.png)

## Run

Use Python 3.11–3.14. On Windows, extract the entire folder and double-click **Play.bat**. It checks for Pygame and installs it in a local .deps folder if needed. The first installation needs internet access.

Alternatively, open a terminal in this directory and run these commands in a fresh Python environment.

```sh
python -m pip install -r requirements.txt
python main.py
```

The requirements select standard Pygame for Python 3.11–3.13 and Pygame Community Edition for 3.14. Both use the pygame module. Install only one in an environment.

## Play

Start on 1. Click adjacent tiles or hold the left mouse button and drag. Move horizontally or vertically and visit every tile exactly once. The orange ring marks the next number. Save the final number for the last tile.

Move back one tile to undo. Press **R** to restart. **Levels** or **Esc** opens and closes the level picker. Selecting a board starts a fresh attempt. The timer starts on the first move and pauses in the picker.

A solved board shows **Solved!** and advances automatically. The last board returns to the picker. Completion marks last until you close the game.

## Tests

Run `python test_logic.py` without Pygame. It tests adjacency, legal moves, undo, complete and invalid paths, and replays a solution for every board. Run `python test_ui.py` with Pygame for a headless input and progression test.

The three required functions are in logic.py. Each cell is a zero-based (row, column) tuple. In levels.py, the first entry in each numbers list represents 1, the second represents 2, and so on. main.py handles drawing and mouse input.

## AI assistance

I used OpenAI ChatGPT (Codex) to implement the game, design boards, write tests and prepare this README. Example prompts adapted from the project brief and conversation:

- Build a Python Zip puzzle with Pygame. Keep the three rule functions independent of the display.
- Add mouse dragging, single clicks, backtracking and a restart key. Test every level with a valid route.
- Prepare the project files and README before working on the video explanation.
