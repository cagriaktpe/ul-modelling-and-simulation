import curses
from time import sleep

from game_of_life.grid import LifeGrid

__all__ = ["CursesView"]

class CursesView:
    def __init__(self, pattern, gen=10, frame_rate=2, bbox=None):
        self.pattern = pattern
        self.gen = gen
        self.frame_rate = frame_rate
        if bbox is None:
            rows = pattern.rows or 30
            cols = pattern.cols or 50
            # Minimum boyut şartı kaldırıldı — direkt pattern boyutlarını kullan
            height = rows
            width = cols
            self.bbox = (0, 0, width, height)
        else:
            self.bbox = bbox

    def show(self):
        curses.wrapper(self._draw)

    def _draw(self, screen):
        current_grid = LifeGrid(self.pattern)
        curses.curs_set(0)
        screen.clear()

        try:
            # Show explicit initial state
            header = "Initial state\n"
            screen.addstr(0, 0, header + current_grid.as_string(self.bbox))
            screen.refresh()
            sleep(2)
        except curses.error:
            raise ValueError(
                f"Error: terminal too small for pattern '{self.pattern.name}'"
            )

        for gen_num in range(1, self.gen + 1):
            current_grid.evolve()
            header = f"Generation: {gen_num}\n"
            screen.addstr(0, 0, header + current_grid.as_string(self.bbox))
            screen.refresh()
            sleep(2)

        # After final generation, prompt user to press Enter to exit
        start_col, start_row, end_col, end_row = self.bbox
        footer_row = (end_row - start_row) + 2
        try:
            screen.addstr(footer_row, 0, "Press Enter to exit...")
        except curses.error:
            # If there's no space, overwrite the top line below header
            screen.addstr(1, 0, "Press Enter to exit...")
        screen.refresh()
        curses.echo()
        screen.nodelay(False)
        while True:
            ch = screen.getch()
            if ch in (10, 13):
                break
