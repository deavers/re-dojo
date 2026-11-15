"""[Lab 23] Reference solution (SPOILER). Commands for check/lab23_selftest (see dojo_selftest.hpp).

g_Caravan +0x08 = head; every wagon has next at +0x08, prev at +0x10, name at +0x18, gold at +0x28. The strongbox
is the fourth wagon from the head: head -> next -> next -> next. A scan for the name "Strongbox" finds 32 wagons:
31 of them are spares in the pool at g_Caravan +0x18 (same flags, old links still set, not reachable from the
head). All 37 wagons take their ids from one shuffled range, so the ids of the other caravan wagons leave no gap
that names the strongbox; picking one by id is a guess among 32 (31 spares: the pool entries below). The spares
also weigh as much as the strongbox, so the total load on screen minus the other five wagons' weights fits all 32
as well. (The win check's snapshot g_Start keeps raw pointers to the wagons in order - reading it is a known
exception, guide section 6.) The gold is
never shown and no action changes it, so value scans do not find it, and the guild counts once per run. Walking from the tail works as well (tail +0x10 -> prev -> prev).
"""

GOLD = 0x28


def answer() -> str:
    return f"chain obj 0x08 0x08 0x08 0x08 {hex(GOLD)} u32 7777\n"


WRONG = [
    # A spare wagon with the same name from the pool (outside the list): first, last and every one between. A pick by
    # id or by weight (total load minus the other wagons) among the 32 "Strongbox" wagons is one of these.
    *[f"chain obj 0x18 {hex(8 * k)} {hex(GOLD)} u32 7777\n" for k in range(31)],
    # Every wagon called "Strongbox" filled (the live one and all 31 spares).
    f"chain obj 0x08 0x08 0x08 0x08 {hex(GOLD)} u32 7777\n"
    + "".join(f"chain obj 0x18 {hex(8 * k)} {hex(GOLD)} u32 7777\n" for k in range(31)),
    # One wagon too early (Cloth) and one too late (Spice).
    f"chain obj 0x08 0x08 0x08 {hex(GOLD)} u32 7777\n",
    f"chain obj 0x08 0x08 0x08 0x08 0x08 {hex(GOLD)} u32 7777\n",
    # Right wagon, wrong field (weight at +0x2C).
    "chain obj 0x08 0x08 0x08 0x08 0x2C u32 7777\n",
    # Right field written as 2 bytes: the high half of the old gold stays.
    f"chain obj 0x08 0x08 0x08 0x08 {hex(GOLD)} u16 7777\n",
    # Above the goal.
    f"chain obj 0x08 0x08 0x08 0x08 {hex(GOLD)} u32 7778\n",
    # Right gold, but the list broken afterwards (head cleared).
    f"chain obj 0x08 0x08 0x08 0x08 {hex(GOLD)} u32 7777\npoke 0x08 u64 0\n",
    # Treating the caravan as an array: wagons are not 0x40 apart in memory.
    f"chain obj 0x08 {hex(3 * 0x40 + GOLD)} u32 7777\n",
    # Malformed command (exit 2).
    "chain obj 0x08 gold u32 7777\n",
]
