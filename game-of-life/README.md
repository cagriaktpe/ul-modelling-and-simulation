This project implements the Game of Life according to the following requirements:

*The grid should consist of at least 30 rows and 50 columns.
*Get the initial configuration of the grid from the user.
*Assume periodic boundary conditions.

The project can be installed as follows:
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -e .

Example usage:
python -m game_of_life -p Custom -g 10  # User specifies grid in the patterns.toml

python -m game_of_life --manual --rows 30 --cols 50 -g 5  # User specifies grid on the CLI

Notes:
* Periodic boundary conditions can be tested with the BoundaryTest pre-made pattern.
* -g stands for generation. Its default value is 10 and it is optional.
* Other arguments can be seen using -h in the terminal or by visiting cli.py to see all arguments.
* The program starts with the initial state and waits 2 seconds before moving to the next evolved state and so on. The user can press Enter to exit the program at the end.
