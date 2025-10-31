"""
tetris game made with python
"""

import os
import time
import msvcrt
from random import randint

CHAR_LEN = 2
ROW_NUMBER = 20
COL_NUMBER = 10
BLOCK_CHAR = "[]"
EMPTY_BLOCK = "  "
delta = 0.5
block_falling = [False]

active_blocks: list[tuple[int, int]] = []
settled = set()


def render():
    for i in range(5):
        print()
    for row in range(ROW_NUMBER):
        print("\t\t|", end="")
        for col in range(COL_NUMBER):
            if (row, col) in active_blocks:
                print(BLOCK_CHAR, end="")
            elif (row, col) in settled:
                print(BLOCK_CHAR, end="")
            else:
                print(EMPTY_BLOCK, end="")
        print("|")
    print("\t\t" + "-" * (CHAR_LEN * COL_NUMBER + 2))


def update_screen():
    os.system("cls" if os.name == "nt" else "clear")
    render()
    time.sleep(delta)


def generate_block():
    # TODO: generate random type of block

    # (0, 0) (1, 0) (2, 0) (3, 1)
    y_center = COL_NUMBER // 2

    blocks = {"L": [(0, y_center), (1, y_center), (2, y_center), (2, y_center + 1)]}

    blocks_keys = list(blocks.keys())

    return blocks[blocks_keys[randint(0, len(blocks_keys) - 1)]]


def spawn_block() -> None:
    blocks = generate_block()
    for block in blocks:
        if block in settled:
            print("GAME OVER")
            exit()

        active_blocks.append(block)

    block_falling[0] = True


def clear_lines():
    global settled
    # get lines to be clear
    full_rows = [
        x
        for x in range(ROW_NUMBER)
        if all((x, y) in settled for y in range(COL_NUMBER))
    ]

    if not full_rows:
        return

    # remove full rows
    for x in full_rows:
        settled = {(i, j) for (i, j) in settled if i != x}

    for row in sorted(full_rows):
        settled = {(i + 1 if i < row else i, j) for (i, j) in settled}


def move_blocks():
    if not active_blocks:
        return

    new_positions: list[tuple[int, int]] = []

    for block in active_blocks:
        x, y = block
        if (x + 1, y) in settled or x == ROW_NUMBER - 1:
            settled.update(active_blocks)
            active_blocks.clear()
            block_falling[0] = False
            return

        new_positions.append((x + 1, y))

    active_blocks[:] = new_positions


def handle_input():
    global delta  # time between each frame
    if msvcrt.kbhit():
        key = msvcrt.getch().decode()
        dy = 0

        if key == "a":
            dy = -1
        elif key == "d":
            dy = 1
        elif key == "s":
            delta = 0.1

        # checks bound before moving
        is_horizontal_bound_valid = all(
            0 <= y + dy < COL_NUMBER and (x, y + dy) not in settled
            for x, y in active_blocks
        )
        if is_horizontal_bound_valid:
            active_blocks[:] = [(x, y + dy) for x, y in active_blocks]

        key = None
    else:
        delta = 0.5


if __name__ == "__main__":
    while True:
        update_screen()
        handle_input()
        move_blocks()
        if not block_falling[0]:
            clear_lines()
            spawn_block()
