"""Fastest shortest-path solver for #-walled grid mazes.

Reads the single file in /input, whose mazes are separated by one
blank line, and writes one answer per maze to /output/<id>.out:
the fewest 4-directional moves from S to E, or -1 if unreachable.

Method: each maze is flattened into a bytearray padded with a wall
border (so neighbour checks need no bounds tests), then a level-by-
level BFS runs on integer cell indices, marking visited cells by
turning them into walls in place.
"""

import os

WALL = 35  # ord('#')


def solve(rows):
    cols = len(rows[0])
    width = cols + 2
    grid = bytearray(b"#" * width)
    for row in rows:
        grid += b"#"
        grid += row
        grid += b"#"
    grid += b"#" * width

    start = grid.index(83)  # 'S'
    target = grid.index(69)  # 'E'
    grid[start] = WALL

    frontier = [start]
    dist = 0
    g = grid
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for pos in frontier:
            nb = pos - 1
            if nb == target:
                return dist
            if g[nb] != WALL:
                g[nb] = WALL
                append(nb)
            nb = pos + 1
            if nb == target:
                return dist
            if g[nb] != WALL:
                g[nb] = WALL
                append(nb)
            nb = pos - width
            if nb == target:
                return dist
            if g[nb] != WALL:
                g[nb] = WALL
                append(nb)
            nb = pos + width
            if nb == target:
                return dist
            if g[nb] != WALL:
                g[nb] = WALL
                append(nb)
        frontier = nxt
    return -1


def main():
    name = os.listdir("/input")[0]
    stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()

    answers = []
    for block in data.strip(b"\n").split(b"\n\n"):
        rows = [row.rstrip(b"\r") for row in block.split(b"\n") if row]
        if rows:
            answers.append(str(solve(rows)))

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
