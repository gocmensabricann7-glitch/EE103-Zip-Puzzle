"""Exercise the actual game loop without opening a desktop window."""
import os
from unittest.mock import patch

os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame as pg
import main
from test_logic import ROUTES, route
from levels import LEVELS


def click(pos):
    return pg.event.Event(pg.MOUSEBUTTONDOWN, button=1, pos=pos)


def drag(pos):
    return pg.event.Event(pg.MOUSEMOTION, pos=pos, buttons=(1, 0, 0))


def test_ui():
    frames = []
    first = [main.center(cell, 3) for cell in route(LEVELS[0], ROUTES[0])]
    frames.append(([click(first[0]), drag(first[2]), drag(first[1])], (0, 2, False, False)))
    frames.append(([pg.event.Event(pg.KEYDOWN, key=pg.K_r)], (0, 0, False, False)))
    frames.append(([click(main.BUTTONS[0].center)], (0, 0, True, False)))
    frames.append(([click(main.PICKS[0].center)], (0, 0, False, False)))
    for i, level in enumerate(LEVELS):
        positions = [main.center(cell, level["size"]) for cell in route(level, ROUTES[i])]
        events = [click(positions[0])]
        for pos in positions[1:]:
            events.append(drag(pos) if i % 2 == 0 else click(pos))
        frames.append((events, (i, len(positions), False, True)))
        frames.append(([], (min(i + 1, 14), 0, i == 14, False)))

    observed = []
    def record(index, path, seconds, menu, won):
        observed.append((index, len(path), menu, won))

    inputs = [events for events, expected in frames] + [[pg.event.Event(pg.QUIT)]]
    with patch.object(pg.event, "get", side_effect=inputs), \
         patch.object(pg.time, "get_ticks", side_effect=range(0, 100000, 2000)), \
         patch.object(main, "sidebar", side_effect=record):
        main.main()
    assert observed == [expected for events, expected in frames], observed
    main.font.cache_clear()


if __name__ == "__main__":
    test_ui()
    print("Mouse, undo, restart, picker and all 15 transitions passed.")
