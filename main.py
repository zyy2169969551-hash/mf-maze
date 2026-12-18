"""Fastest Python maze shortest-path solver.

One file holds several mazes separated by a blank line; one answer
line per maze: fewest S->E moves, or -1. Each maze is padded with a
wall border into a flat bytearray so BFS neighbour checks need no
bounds tests, visited cells are marked in place, and the frontier is
a plain list consumed by index (no deque overhead). Open grids take
the Manhattan shortcut. Reads /input/<id>.in -> /output/<id>.out in
the harness; stdin -> stdout when run by hand.
"""
import glob
import os
import sys

WALL = 35  # ord('#')


def maze_distance(block):
    """block: bytes of one maze, rows joined by b'\\n', no trailing LF."""
    nl = block.find(b"\n")
    cols = len(block) if nl < 0 else nl
    rows = block.count(b"\n") + 1
    start = block.find(b"S")
    end = block.find(b"E")
    if b"#" not in block:  # open grid: Manhattan distance is optimal
        sr, sc = divmod(start, cols + 1)
        er, ec = divmod(end, cols + 1)
        return abs(sr - er) + abs(sc - ec)
    width = cols + 2
    border = b"#" * width
    grid = bytearray(border)
    for line in block.split(b"\n"):
        grid += b"#"
        grid += line
        grid += b"#"
    grid += border
    s = grid.find(b"S")
    e = grid.find(b"E")
    grid[s] = WALL
    frontier = [s]
    dist = 0
    w = width
    g = grid
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            nb = cell - 1
            if nb == e:
                return dist
            if g[nb] != WALL:
                g[nb] = WALL
                append(nb)
            nb = cell + 1
            if nb == e:
                return dist
            if g[nb] != WALL:
                g[nb] = WALL
                append(nb)
            nb = cell - w
            if nb == e:
                return dist
            if g[nb] != WALL:
                g[nb] = WALL
                append(nb)
            nb = cell + w
            if nb == e:
                return dist
            if g[nb] != WALL:
                g[nb] = WALL
                append(nb)
        frontier = nxt
    return -1


def solve(data):
    """data: bytes holding one or more mazes, blank line between."""
    data = data.strip(b"\n")
    if not data:
        return b""
    answers = [str(maze_distance(block)) for block in data.split(b"\n\n")]
    return ("\n".join(answers) + "\n").encode()


def main():
    ins = sorted(glob.glob("/input/*.in"))
    if ins:
        os.makedirs("/output", exist_ok=True)
        for path in ins:
            base = os.path.basename(path)[:-3]
            with open(path, "rb") as f:
                result = solve(f.read())
            with open(f"/output/{base}.out", "wb") as f:
                f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
