"""[Lab 35] Reference solution (SPOILER). The selftest prints CHALLENGE: <seed>; the answer is a Cheat Engine-like
write through g_World +0x08 (souls) into the Warden's allegiance.

NameHash = FNV-1a 32 over the lowercase name, prime 0x01000193, start value 0x6E5A3C2B XOR the salt of the run
(u32 at g_World +0x10; not the standard 0x811C9DC5). The salt changes from run to run, so every hash does too: no
hash is a constant to find in the program or in two censuses. In the game: read the salt, compute
NameHash("Warden"), scan memory for that 4-byte value - one soul - and write 2 (u8) at +0x04 of it. Here the
Warden's index is taken from the seed exactly as lab35_core.hpp picks it (the first draws of the seed), which
stands in for that scan.
"""
SOULS = 96
SOUL_SIZE = 0x30
ALLEGIANCE = 0x04
M32 = 0xFFFFFFFF


def name_hash(name: str, basis: int = 0x6E5A3C2B, lower: bool = True) -> int:
    h = basis
    for ch in (name.lower() if lower else name).encode("ascii"):
        h ^= ch
        h = (h * 0x01000193) & M32
    return h


class Rng:
    def __init__(self, seed: int):
        self.s = (seed | 1) & M32

    def next(self) -> int:
        s = self.s
        s ^= (s << 13) & M32
        s ^= s >> 17
        s ^= (s << 5) & M32
        self.s = s
        return s


def picks(seed: int) -> tuple[int, int, int]:
    rng = Rng(seed)
    warden = rng.next() % SOULS
    lower = rng.next() % SOULS
    while lower == warden:
        lower = rng.next() % SOULS
    upper = rng.next() % SOULS
    while upper in (warden, lower):
        upper = rng.next() % SOULS
    return warden, lower, upper


def salt(seed: int) -> int:
    rng = Rng(seed ^ 0x5A17C0DE)
    rng.next()
    return rng.next()


def write(index: int, value: int = 2, kind: str = "u8", field: int = ALLEGIANCE) -> str:
    return f"chain obj 0x08 {hex(index * SOUL_SIZE + field)} {kind} {value}\n"


def answer_for(challenge: str) -> str:
    return write(picks(int(challenge))[0])


def expected_flag(challenge: str, answer: str) -> str:
    h = 0xCBF29CE484222325
    for byte in f"lab35|{int(challenge)}|2".encode("ascii"):
        h ^= byte
        h = (h * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
    return f"FLAG{{LAB35_{h:016X}}}"


assert name_hash("Warden", basis=0x811C9DC5, lower=False) != name_hash("Warden")


def _w(ch: str) -> int:
    return picks(int(ch))[0]


def _other_seed(ch: str) -> str:
    """The Warden's index for another seed (seed ^ 2: seed | 1 makes N and N + 1 the same census)."""
    other = picks(int(ch) ^ 2)[0]
    return write(other if other != _w(ch) else (other + 1) % SOULS)


WRONG = [
    # The decoys: standard FNV-1a 32 of "warden" and of "Warden" (a stock calculator, no custom basis).
    lambda ch: write(picks(int(ch))[1]),
    lambda ch: write(picks(int(ch))[2]),
    # The Warden of another run (the order changes with the seed).
    _other_seed,
    # Everyone made an ally.
    lambda ch: "".join(write(i) for i in range(SOULS)),
    # The Warden neutral, not an ally / above the goal.
    lambda ch: write(_w(ch), 1),
    lambda ch: write(_w(ch), 3),
    # Written as u32: kind and level of the Warden are wiped.
    lambda ch: write(_w(ch), 2, "u32"),
    # Right soul, but its hit points changed too.
    lambda ch: write(_w(ch)) + write(_w(ch), 999, "i32", 0x08),
    # Another soul given the Warden's hash (with this run's salt) and made an ally (the Warden's own hash left alone).
    lambda ch: (write((_w(ch) + 1) % SOULS, name_hash("Warden", 0x6E5A3C2B ^ salt(int(ch))), "u32", 0x00)
                + write((_w(ch) + 1) % SOULS)),
    # The salt in the world set to 0 (the unsalted hash) and the Warden made an ally: the world must stay as built.
    lambda ch: write(_w(ch)) + "poke 0x10 u32 0\n",
    # The salt left alone, the reserved word after it changed.
    lambda ch: write(_w(ch)) + "poke 0x14 u32 1\n",
    # Wrong stride (0x28 instead of 0x30).
    lambda ch: f"chain obj 0x08 {hex(_w(ch) * 0x28 + ALLEGIANCE)} u8 2\n" if _w(ch) else write(1),
    # The souls pointer itself changed (census moved).
    lambda ch: write(_w(ch)) + "poke 0x08 u64 0\n",
    # Malformed command / outside the census (exit 2).
    "chain obj 0x08 warden u8 2\n",
    lambda ch: f"chain obj 0x08 {hex(SOULS * SOUL_SIZE)} u8 2\n",
]
