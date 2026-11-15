"""[Lab 25] Reference solution (SPOILER). Commands for check/lab25_selftest (pokes + act jump / run / restart).

Runner: pos at +0x00, vel at +0x0C (vel.y at +0x10), gravity at +0x18, jumpSpeed at +0x1C (both a little different
on every start: 9.5 .. 10.1 and 5.5 .. 6.5, so a scan for a value from the source finds nothing); the speed and
height on screen are a display cache (+0x28, +0x2C). The runner moves at 4 m/s, so x = 42 (the middle of the
pillar) comes at t = 10.5 s. With a jump of 6 m/s the fall through y = 12 must happen then:
6 * 10.5 - g * 10.5^2 / 2 = 12  ->  g = 51 / 55.125 = 0.925 (anything from about 0.893 to 0.96 lands), so the
reference writes both gravity and jump speed. Other physics edits work too (e.g. gravity 9.81 and vel.y = 52.64
right after the jump). Writing the position does not: the game logs position, gravity and velocity at the start of
every tick (and every jump it accepts) and decides the landing by replaying that log from the start position, so a
landing field, a position written by hand or a jump in the air ("on the ground" written while flying) does not win.
The log itself is game memory too (a vector in the heap): writing a whole consistent log by hand also wins, but
needs the log's layout and more work than the two floats above (a known exception, guide section 6).
"""

RUN_12S = "act run\n" * 12


def answer() -> str:
    return "poke 0x18 f32 0.925\npoke 0x1C f32 6.0\nact jump\n" + RUN_12S


WRONG = [
    # Ordinary jump, nothing changed.
    "act jump\n" + RUN_12S,
    # Too little gravity (falls through 12 m past the end of the track) and too much (before the pillar).
    "poke 0x18 f32 0.5\nact jump\n" + RUN_12S,
    "poke 0x18 f32 1.2\nact jump\n" + RUN_12S,
    # Gravity turned upside down.
    "poke 0x18 f32 -1.0\nact jump\n" + RUN_12S,
    # A huge jump: lands far behind the end of the track.
    "poke 0x1C f32 100.0\nact jump\n" + RUN_12S,
    # Teleport: the runner put above the pillar by hand, then it falls onto it.
    "poke 0x00 f32 42.0\npoke 0x04 f32 12.5\nact run\n",
    # Teleport mid-flight with the right gravity: the position was written, so the run is spoiled.
    "poke 0x18 f32 0.925\npoke 0x1C f32 6.0\nact jump\nact run\npoke 0x04 f32 20.0\n" + RUN_12S,
    # Teleport in the air: jump, fly a second, put the runner above the pillar with vel.y = 0 and still in the air;
    # it falls onto the ledge in memory, but the replayed run never left the start of the track.
    "act jump\nact run\npoke 0x00 f32 42.0\npoke 0x04 f32 12.5\npoke 0x10 f32 0.0\npoke 0x20 u32 0\nact run\n",
    # The same with the right physics written too (the replay keeps the runner where the physics took it).
    "poke 0x18 f32 0.925\npoke 0x1C f32 6.0\nact jump\nact run\npoke 0x00 f32 42.0\npoke 0x04 f32 12.5\n"
    "poke 0x10 f32 0.0\nact run\n",
    # Air jumps: ordinary physics (inside the start range), "on the ground" written before every jump while flying;
    # ten jumps in a row climb onto the ledge in memory, but the replayed run never jumps in the air.
    "poke 0x18 f32 9.5\npoke 0x1C f32 6.5\n" + "poke 0x20 u32 1\nact jump\nact run\n" * 10 + RUN_12S,
    # Landing fields written after a normal run: on the ground, "landed on the ledge", grounded.
    "act jump\n" + RUN_12S + "poke 0x24 u32 2\npoke 0x20 u32 1\npoke 0x04 f32 12.0\n",
    # The display cache and the display-only landing field.
    "poke 0x28 f32 999.0\nact jump\n" + RUN_12S,
    "poke 0x24 u32 2\n",
    # Unknown action (exit 2).
    "act fly\n",
]
