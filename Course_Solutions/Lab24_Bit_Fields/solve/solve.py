"""[Lab 24] Reference solution (SPOILER). Commands for check/lab24_selftest (see dojo_selftest.hpp).

status at +0x04: bits 0..2 mood (5 = steady, keep), 3..9 level, 10..12 class, 13 poisoned, 14 blessed, 15 reserved,
16..31 quest progress (random on every start - keep). Writing only the low half (u16 at +0x04) changes bits 0..15
and leaves the quest bits alone: 5 | 99 << 3 | 5 << 10 | 1 << 14 = 0x571D. abilities at +0x08 (u16):
Dash 0x0001 | Double Jump 0x0004 | Wall Climb 0x0020 = 0x0025, the curse 0x8000 cleared.
"""

MOOD, LEVEL, CLASS, BLESSED = 5, 99, 5, 1
LOW = MOOD | LEVEL << 3 | CLASS << 10 | BLESSED << 14
ABILITIES = 0x0025


def low(mood=MOOD, level=LEVEL, cls=CLASS, poisoned=0, blessed=BLESSED, reserved=0) -> int:
    return mood | level << 3 | cls << 10 | poisoned << 13 | blessed << 14 | reserved << 15


def answer() -> str:
    return f"poke 0x04 u16 {hex(LOW)}\npoke 0x08 u16 {hex(ABILITIES)}\n"


def _with(status_low: int, abilities: int = ABILITIES) -> str:
    return f"poke 0x04 u16 {hex(status_low)}\npoke 0x08 u16 {hex(abilities)}\n"


WRONG = [
    # The whole status word written as u32: the quest progress (random each start) is wiped.
    f"poke 0x04 u32 {hex(LOW)}\npoke 0x08 u16 {hex(ABILITIES)}\n",
    # Level written as a plain byte at +0x04 (no shift): mood and level bits garbled.
    f"poke 0x04 u8 99\npoke 0x08 u16 {hex(ABILITIES)}\n",
    # Level one bit off (shift 2 instead of 3) and one level short.
    _with(MOOD | LEVEL << 2 | CLASS << 10 | BLESSED << 14),
    _with(low(level=98)),
    # Still poisoned; not blessed; another class (Ranger); mood changed; the reserved bit set.
    _with(low(poisoned=1)),
    _with(low(blessed=0)),
    _with(low(cls=4)),
    _with(low(mood=6)),
    _with(low(reserved=1)),
    # Abilities: the curse kept, an extra flag (Glide), one missing (no Wall Climb).
    _with(LOW, 0x8025),
    _with(LOW, 0x0035),
    _with(LOW, 0x0005),
    # Past the end of the hero (exit 2).
    "poke 0x10 u8 1\n",
]
