"""Cells are (row, column) pairs. Checkpoints are listed in number order."""


def is_adjacent(a, b):
    rows = abs(a[0] - b[0])
    columns = abs(a[1] - b[1])
    return rows + columns == 1


def can_move(path, cell, level):
    size = level["size"]
    numbers = level["numbers"]
    row, column = cell
    if not (0 <= row < size and 0 <= column < size):
        return False
    if not path:
        return cell == numbers[0]
    if cell in path or not is_adjacent(path[-1], cell):
        return False
    if cell == numbers[-1] and len(path) != size * size - 1:
        return False
    if cell in numbers:
        index = numbers.index(cell)
        return numbers[index - 1] in path
    return True


def is_solved(path, level):
    size = level["size"]
    if len(path) != size * size:
        return False
    if path[-1] != level["numbers"][-1]:
        return False
    checked = []
    for cell in path:
        if not can_move(checked, cell, level):
            return False
        checked.append(cell)
    return True


def play(path, cell, level):
    if len(path) >= 2 and cell == path[-2]:
        path.pop()
    elif can_move(path, cell, level):
        path.append(cell)
