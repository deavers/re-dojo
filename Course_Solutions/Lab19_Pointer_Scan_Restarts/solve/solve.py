"""[Lab 19] Reference solution (SPOILER). Stdin for lab19_pointer_scan: mode 1, play a turn, submit the path.

Stable path: g_World +0x768 -> Session, +0xC0 (rosters[4]) -> Registry, +0xF0 -> Entity** list,
+0x128 (index 37) -> hero, +0x12C = gold.
In Cheat Engine: pointer scan for the gold address, restart, find gold again, rescan the pointer list with the
new address; repeat until the g_World-based path is left. The program then rebuilds the world three times
and checks the submitted path in each. One scan in one run shows about 20 real paths to the hero's gold:
nearby (one slot), the event log (12 fields), the session's party (one slot) and six rosters of the same
shape. All but one move the hero after every rebuild, never back to the same place, so they die after the
first restart.
"""

STABLE = "0x768 0xC0 0xF0 0x128 0x12C"
NEARBY, EVENTS, SESSION, PARTY, ROSTERS, LIST, GOLD = 0x20, 0x120, 0x768, 0x10, 0xA0, 0xF0, 0x12C


def _submit(path: str) -> str:
    return f"1\n1\n5\n{path}\n"


def answer() -> str:
    return _submit(STABLE)


WRONG = [
    # Decoy 1: lastSpawned - its gold mirrors the hero's, but it is another entity.
    _submit(f"0x10 {hex(GOLD)}"),
    # Decoy 2: heroSnapshot - a copy refreshed every turn, not the hero.
    _submit(f"0x18 {hex(GOLD)}"),
    # The answer of the previous layout of this lab.
    _submit("0x18 0x08 0x18 0x2C"),
    # Neighbour in the registry list (index 36 instead of 37).
    _submit("0x768 0xC0 0xF0 0x120 0x12C"),
    # Right entity, wrong field (+0x128 is the last skill).
    _submit("0x768 0xC0 0xF0 0x128 0x128"),
    # A bucket of the registry instead of its list pointer.
    _submit("0x768 0xC0 0xE8 0x128 0x12C"),
    # Every path one pointer scan can show in one run except the stable one. Each of them is a real path to the
    # hero's gold in the world it was found in, but the hero moves after every rebuild, never back to the same place.
    # nearby[slot] -> gold:
    *[_submit(f"{hex(NEARBY + 8 * slot)} {hex(GOLD)}") for slot in range(32)],
    # events[i].source / .target -> gold:
    *[_submit(f"{hex(EVENTS)} {hex(0x08 + 0x18 * i + field)} {hex(GOLD)}") for i in range(64) for field in (0, 8)],
    # session -> party[slot] -> gold:
    *[_submit(f"{hex(SESSION)} {hex(PARTY + 8 * slot)} {hex(GOLD)}") for slot in range(8)],
    # session -> one of the five reshuffled rosters -> list -> any index -> gold (same shape as the answer):
    *[_submit(f"{hex(SESSION)} {hex(ROSTERS + 8 * k)} {hex(LIST)} {hex(8 * i)} {hex(GOLD)}")
      for k in (0, 1, 2, 3, 5) for i in range(48)],
    # The format example from the README and the prompt is not a path.
    _submit("0x100 0x8 0x4"),
    # Malformed path (exit 2).
    _submit("hello"),
]
