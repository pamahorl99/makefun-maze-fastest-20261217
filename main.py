import os
import sys

# Translation table: open cells ('.', 'S', 'E') become 1, everything else
# (walls '#', row-ending newlines) becomes 0. Translating in C turns the
# neighbour test in the hot loop into a single comparison against 1, and
# visited cells are overwritten with the expanding side's mark (2 or 3).
_TABLE = bytes(1 if i in (46, 83, 69) else 0 for i in range(256))


def solve(chunk):
    nl = chunk.find(10)
    cols = nl if nl >= 0 else len(chunk)
    stride = cols + 1  # row width including the newline byte
    start = chunk.find(83)  # 'S'
    goal = chunk.find(69)  # 'E'
    srow, scol = divmod(start, stride)
    grow, gcol = divmod(goal, stride)
    manhattan = abs(srow - grow) + abs(scol - gcol)
    if manhattan == 1:
        return 1
    rows = (len(chunk) + 1) // stride
    if rows == 1 or cols == 1:
        # A straight corridor: blocked iff a wall lies between S and E.
        lo, hi = (start, goal) if start < goal else (goal, start)
        return -1 if 35 in chunk[lo:hi] else manhattan
    if 35 not in chunk:
        return manhattan  # open grid: Manhattan distance is achievable

    # Pad with one zero row above and below. The newline byte at the end
    # of every row (translated to 0) already blocks left/right wrap, so
    # no bounds checks are needed in the search at all.
    grid = bytearray(stride)
    grid += chunk.translate(_TABLE)
    grid += bytes(stride + 1)
    start += stride
    goal += stride
    grid[start] = 2
    grid[goal] = 3

    # Bidirectional BFS, expanding the smaller frontier one whole level
    # at a time. When an expansion first touches a cell visited by the
    # other side, that cell's distance from the other end is exactly the
    # other frontier's distance (any shorter meeting would have been
    # found a level earlier), so the answer is da + 1 + db.
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    mark_a = 2
    mark_b = 3
    g = grid
    w = stride
    while True:
        if len(front_b) < len(front_a):
            front_a, front_b = front_b, front_a
            dist_a, dist_b = dist_b, dist_a
            mark_a, mark_b = mark_b, mark_a
        total = dist_a + 1 + dist_b
        nxt = []
        append = nxt.append
        ma = mark_a
        mb = mark_b
        for pos in front_a:
            nb = pos - 1
            v = g[nb]
            if v == 1:
                g[nb] = ma
                append(nb)
            elif v == mb:
                return total
            nb = pos + 1
            v = g[nb]
            if v == 1:
                g[nb] = ma
                append(nb)
            elif v == mb:
                return total
            nb = pos - w
            v = g[nb]
            if v == 1:
                g[nb] = ma
                append(nb)
            elif v == mb:
                return total
            nb = pos + w
            v = g[nb]
            if v == 1:
                g[nb] = ma
                append(nb)
            elif v == mb:
                return total
        if not nxt:
            return -1
        front_a = nxt
        dist_a += 1


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], "rb") as fh:
            data = fh.read()
        out_path = None
    else:
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        name = os.listdir(in_dir)[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        stem = name[:-3] if name.endswith(".in") else name
        out_path = os.path.join(out_dir, stem + ".out")
    answers = []
    append = answers.append
    for chunk in data.split(b"\n\n"):
        if chunk.endswith(b"\n"):
            chunk = chunk[:-1]
        if chunk:
            append(str(solve(chunk)))
    text = "\n".join(answers) + "\n"
    if out_path is None:
        sys.stdout.write(text)
    else:
        with open(out_path, "w") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
