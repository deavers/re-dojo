"""[Lab 19] Reference solution (SPOILER). Stdin for lab19_pointer_scan: mode 1, play a turn, submit the path.

Stable path: g_World +0x18 -> Registry, +0x08 -> Entity** list, +0x18 (index 3) -> hero, +0x2C = gold.
In Cheat Engine: pointer scan for the gold address, restart, find gold again, rescan the pointer list with the
new address; repeat until the g_World-based path is left. The program then rebuilds the world three times
and checks the submitted path in each. The shortest path in one run is g_World +0x28 + 8 * slot -> hero:
the nearby list puts the hero into another slot on every rebuild, so it dies after the first restart.
"""


def answer() -> str:
    return "1\n1\n5\n0x18 0x08 0x18 0x2C\n"


WRONG = [
    # Decoy 1: lastSpawned - its gold mirrors the hero's, but it is another entity.
    "1\n1\n5\n0x10 0x2C\n",
    # Decoy 2: heroSnapshot - a copy refreshed every turn, not the hero.
    "1\n1\n5\n0x20 0x2C\n",
    # Neighbour in the list (index 2 instead of 3).
    "1\n1\n5\n0x18 0x08 0x10 0x2C\n",
    # Registry +0x00 is count/capacity, not a pointer.
    "1\n1\n5\n0x18 0x00 0x18 0x2C\n",
    # Right entity, wrong field (+0x28 is flags).
    "1\n1\n5\n0x18 0x08 0x18 0x28\n",
    # nearby[slot] -> gold: in every run exactly one of these is a real path to the hero's gold in the current
    # world, but the hero moves to another slot on each rebuild, so all of them must fail.
    *[f"1\n1\n5\n{hex(0x28 + 8 * slot)} 0x2C\n" for slot in range(8)],
    # The format example from the README and the prompt is not a path (outside the world object).
    "1\n1\n5\n0x100 0x8 0x4\n",
    # Malformed path (exit 2).
    "1\n1\n5\nhello\n",
]
