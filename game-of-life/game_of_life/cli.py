import argparse

from game_of_life import __version__, patterns, views

def get_command_line_args():
    parser = argparse.ArgumentParser(
        prog="game_of_life",
        description="Game of Life CLI",
    )

    parser.add_argument(
        "--version", action="version", version=f"%(prog)s v{__version__}"
    )

    parser.add_argument(
        "-p",
        "--pattern",
        choices=[pat.name for pat in patterns.get_all_patterns()],
        default="Blinker",
        help="take a pattern for the Game of Life (default: %(default)s)",
    )

    parser.add_argument(
        "-a",
        "--all",
        action="store_true",
        help="show all available patterns in a sequence",
    )

    parser.add_argument(
        "-v",
        "--view",
        choices=views.__all__,
        default="CursesView",
        help="display the life grid in a specific view (default: %(default)s)",
    )

    parser.add_argument(
        "-g",
        "--gen",
        metavar="NUM_GENERATIONS",
        type=int,
        default=10,
        help="number of generations (default: %(default)s)",
    )

    parser.add_argument(
        "-f",
        "--fps",
        metavar="FRAMES_PER_SECOND",
        type=int,
        default=7,
        help="frames per second (default: %(default)s)",
    )
    parser.add_argument(
        "--rows",
        metavar="NUM_ROWS",
        type=int,
        default=30,
        help="grid rows (min 30; default: %(default)s)",
    )
    parser.add_argument(
        "--cols",
        metavar="NUM_COLS",
        type=int,
        default=50,
        help="grid cols (min 50; default: %(default)s)",
    )
    parser.add_argument(
        "--manual",
        action="store_true",
        help="manually enter alive cells instead of using a preset pattern",
    )
    
    return parser.parse_args()