import sys

from game_of_life import patterns, views
from game_of_life.cli import get_command_line_args

def main():
    args = get_command_line_args()
    View = getattr(views, args.view)
    if args.all:
        for pattern in patterns.get_all_patterns():
            # attach grid size defaults if not present
            if pattern.rows is None:
                pattern.rows = args.rows
            if pattern.cols is None:
                pattern.cols = args.cols
            _show_pattern(View, pattern, args)
    else:
        if args.manual:
            rows = args.rows
            cols = args.cols
            pattern = patterns.build_manual_pattern(rows=rows, cols=cols)
        else:
            pattern = patterns.get_pattern(name=args.pattern)
            # use given grid size or pattern’s own
            pattern.rows = args.rows if pattern.rows is None else pattern.rows
            pattern.cols = args.cols if pattern.cols is None else pattern.cols
        _show_pattern(
            View,
            pattern,
            args
        )

def _show_pattern(View, pattern, args):
    try:
        View(pattern=pattern, gen=args.gen, frame_rate=args.fps).show()
    except Exception as error:
        print(error, file=sys.stderr)

if __name__ == "__main__":
    main()
