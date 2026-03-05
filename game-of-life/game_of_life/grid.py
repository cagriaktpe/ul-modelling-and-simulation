import collections

ALIVE = "1"
DEAD = "."

class LifeGrid:
    def __init__(self, pattern):
        self.pattern = pattern

    def evolve(self):
        neighbors = (
            (-1, -1),  # Above left
            (-1, 0),  # Above
            (-1, 1),  # Above right
            (0, -1),  # Left
            (0, 1),  # Right
            (1, -1),  # Below left
            (1, 0),  # Below
            (1, 1),  # Below right
        )
        num_neighbors = collections.defaultdict(int)
        rows = self.pattern.rows
        cols = self.pattern.cols
        wrap = rows is not None and cols is not None
        for row, col in self.pattern.alive_cells:
            for drow, dcol in neighbors:
                nr = row + drow
                nc = col + dcol
                if wrap:
                    nr %= rows
                    nc %= cols
                num_neighbors[(nr, nc)] += 1

        stay_alive = {
            cell for cell, num in num_neighbors.items() if num == 3
        } & self.pattern.alive_cells
        come_alive = {
            cell for cell, num in num_neighbors.items() if num in {2, 3}
        } - self.pattern.alive_cells

        self.pattern.alive_cells = stay_alive | come_alive

    def as_string(self, bounding_box):
        start_col, start_row, end_col, end_row = bounding_box
        display = [self.pattern.name.center(2 * (end_col - start_col))]
        rows = self.pattern.rows
        cols = self.pattern.cols
        wrap = rows is not None and cols is not None
        for row in range(start_row, end_row):
            display_row = []
            for col in range(start_col, end_col):
                r = row % rows if wrap else row
                c = col % cols if wrap else col
                display_row.append(ALIVE if (r, c) in self.pattern.alive_cells else DEAD)
            display.append(" ".join(display_row))
        return "\n ".join(display)

    def __str__(self):
        return (
            f"{self.pattern.name}:\n"
            f"Alive cells -> {sorted(self.pattern.alive_cells)}"
        )