from logic import is_adjacent, can_move, is_solved, play
from levels import LEVELS

# Known complete routes for regression testing.
ROUTES = [
    "RRDLLDRR",
    "LURRDDLL",
    "RULUURDRDDRUUUL",
    "RRRDLDRDLLLUURD",
    "DDDRUUURRDDDLUU",
    "URDRUUUULLLLDDDDRUUURRDL",
    "LLDRRRURDDLDRDLLUULDDLUU",
    "LLULDLUURULURRRRDLLDRDRU",
    "RRULLUUUURDDDRUUURRRDLLDRRDDDLUULDD",
    "DDRRRDLLDRRRUUULLLURRRULLLLLDDDDDRU",
    "UUULLLDDDLUUULDDDDDRURDRRRULLURULUR",
    "RULLDLULDLUURRRRRULLLLLLDDDDRDLDRRUURDDRUURDDRUU",
    "DDLULLLDLUURULUURDRURRDLDLDRRURUURDDDDDDLLLULDLL",
    "RDLDRDLDRRUUUURDDRUURRRDLLDRRDLLLLDRRRRDLLDRRDLLLLLLLUURDRURDRU",
    "DRUUUULLULDLLLUURDRURRRDRURDDDDDDDLLLUUURULLLLLDDDDRRRULLURRULL",
]

def route(level, directions):
    moves = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    cells = [level["numbers"][0]]
    for direction in directions:
        r, c = cells[-1]
        dr, dc = moves[direction]
        cells.append((r + dr, c + dc))
    return cells


def test_rules():
    level = LEVELS[0]
    solution = route(level, ROUTES[0])
    assert is_adjacent((0, 0), (0, 1))
    assert is_adjacent((1, 1), (0, 1))
    assert not is_adjacent((0, 0), (1, 1))
    assert not is_adjacent((0, 0), (0, 0))
    assert not is_adjacent((0, 0), (0, 2))
    assert can_move([], (0, 0), level)
    assert not can_move([], (0, 1), level)
    assert can_move(solution[:1], (0, 1), level)
    assert not can_move(solution[:1], (-1, 0), level)
    assert not can_move(solution[:1], (1, 1), level)
    assert not can_move(solution[:2], (0, 0), level)
    assert not can_move([(0, 0), (1, 0)], (2, 0), level)
    small = {"size": 2, "numbers": [(0, 0), (1, 0)]}
    assert not can_move([(0, 0)], (1, 0), small)
    assert is_solved(solution, level)
    assert not is_solved(solution[:-1], level)
    assert not is_solved(solution[::-1], level)
    assert not is_solved(solution[:2] + solution[1:2] + solution[3:], level)
    assert not is_solved(route(level, "DDRUURDD"), level)
    path = solution[:3]
    play(path, path[-2], level)
    assert path == solution[:2]


def test_levels():
    assert len(LEVELS) == len(ROUTES) == 15
    for level, moves in zip(LEVELS, ROUTES):
        path = []
        for cell in route(level, moves):
            assert can_move(path, cell, level)
            play(path, cell, level)
        assert is_solved(path, level)


if __name__ == "__main__":
    test_rules()
    test_levels()
    print("Rules passed. All 15 levels solved.")
