from dataclasses import dataclass
from pathlib import Path

try:
    import tomllib
except ImportError:
    import tomli as tomllib

PATTERNS_FILE = Path(__file__).parent / "patterns.toml"

@dataclass
class Pattern:
    name: str
    alive_cells: set[tuple[int, int]]
    rows: int | None = None
    cols: int | None = None

    @classmethod
    def from_toml(cls, name, toml_data):
        return cls(
            name,
            alive_cells={tuple(cell) for cell in toml_data["alive_cells"]},
            rows=toml_data.get("rows"),
            cols=toml_data.get("cols"),
        )

def get_pattern(name, filename=PATTERNS_FILE):
        data = tomllib.loads(filename.read_text(encoding="utf-8"))
        return Pattern.from_toml(name, toml_data=data[name])

def get_all_patterns(filename=PATTERNS_FILE):
    data = tomllib.loads(filename.read_text(encoding="utf-8"))
    return [
        Pattern.from_toml(name, toml_data) for name, toml_data in data.items()
    ]

def build_manual_pattern(rows: int, cols: int) -> Pattern:
    name = "Manual"
    print(
        "Enter alive cells as 'row,col' per line; blank line to finish."
    )
    print(f"Grid size: {rows}x{cols}. Rows indexed 0..{rows-1}, Cols 0..{cols-1}.")
    alive: set[tuple[int, int]] = set()
    while True:
        try:
            line = input("> ").strip()
        except EOFError:
            break
        if line == "":
            break
        try:
            r_str, c_str = line.split(",")
            r = int(r_str)
            c = int(c_str)
            if r < 0 or r >= rows or c < 0 or c >= cols:
                print("Out of bounds. Try again.")
                continue
            alive.add((r, c))
        except ValueError:
            print("Invalid format. Use row,col with integers.")
            continue

    return Pattern(name=name, alive_cells=alive, rows=rows, cols=cols)