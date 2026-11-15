"""[Crackme 14] Reference command planner (SPOILER). Interactive: the binary prints "CHALLENGE: XXXXXXXX".

Dials start as the challenge bytes (d[0] = lowest). Character for case k: chr(0x21 + (k ^ r)), r starts at
(challenge >> 3) & 0x1F and becomes (r * 5 + k + 3) & 0x1F after each command. Every dial has cases that touch
only that dial; a breadth-first search per dial (256 states) finds the shortest way to the signal, then case 31
sends it. The tower is re-simulated in Python (all cases) to check the plan before it is sent.
"""
from collections import deque

SIGNAL = [0x54, 0x4F, 0x57, 0x52]
MISSING = {1, 13, 22, 29}


def rol8(v: int, n: int) -> int:
    return ((v << n) | (v >> (8 - n))) & 0xFF


# Cases that change one dial only: dial -> {case: function}.
SINGLE = {
    0: {0: lambda v: (v + 1) & 0xFF, 3: lambda v: rol8(v, 1), 12: lambda v: v ^ 0xA5, 30: lambda v: rol8(v, 7)},
    1: {2: lambda v: (v + 1) & 0xFF, 5: lambda v: rol8(v, 1), 16: lambda v: v ^ 0xFF, 23: lambda v: (v + 0x11) & 0xFF,
        27: lambda v: (v - 1) & 0xFF},
    2: {4: lambda v: (v + 1) & 0xFF, 9: lambda v: rol8(v, 1), 10: lambda v: (v - 3) & 0xFF, 18: lambda v: v ^ 0x3C,
        24: lambda v: rol8(v, 4)},
    3: {6: lambda v: (v + 1) & 0xFF, 11: lambda v: rol8(v, 1), 20: lambda v: rol8(v, 3), 26: lambda v: v ^ 0x81},
}


def simulate(challenge: int, cases) -> tuple[list[int], bool, bool]:
    d = [(challenge >> (8 * i)) & 0xFF for i in range(4)]
    alarm = sent = False
    for k in cases:
        if sent:
            alarm = True
        if k == 31:
            sent = True
        elif k in (17, 21) or k in MISSING or k > 31:
            alarm = True
            if k == 21:
                d[0] = d[1] = 0
        elif k == 7:
            d[0], d[3] = d[3], d[0]
        elif k == 8:
            d[1] ^= d[2]
        elif k == 14:
            d[3] = (d[3] + d[1]) & 0xFF
        elif k == 15:
            d = d[1:] + d[:1]
        elif k == 19:
            d[0] = (d[0] - d[2]) & 0xFF
        elif k == 25:
            d[0] = (d[0] + d[1] + d[2]) & 0xFF
        elif k == 28:
            d[2] = (d[2] + d[0]) & 0xFF
        else:
            dial = next(i for i in range(4) if k in SINGLE[i])
            d[dial] = SINGLE[dial][k](d[dial])
    return d, alarm, sent


def path(dial: int, start: int, goal: int) -> list[int]:
    prev = {start: None}
    q = deque([start])
    while q:
        v = q.popleft()
        if v == goal:
            break
        for k, f in SINGLE[dial].items():
            w = f(v)
            if w not in prev:
                prev[w] = (v, k)
                q.append(w)
    out = []
    v = goal
    while prev[v] is not None:
        v, k = prev[v]
        out.append(k)
    return out[::-1]


def plan(challenge: int) -> list[int]:
    cases = []
    for i in range(4):
        cases += path(i, (challenge >> (8 * i)) & 0xFF, SIGNAL[i])
    return cases + [31]


def encode(challenge: int, cases, r0=None, rolling: bool = True) -> str:
    r = (challenge >> 3) & 0x1F if r0 is None else r0
    out = []
    for k in cases:
        out.append(chr(0x21 + (k ^ r)))
        if rolling:
            r = (r * 5 + k + 3) & 0x1F
    return "".join(out)


def answer_for(challenge: str) -> str:
    c = int(challenge, 16)
    cases = plan(c)
    assert simulate(c, cases) == (SIGNAL, False, True)
    return encode(c, cases) + "\n"


def expected_flag(challenge: str, answer: str) -> str:
    seal = f"cm14|{int(challenge, 16):08X}|" + "".join(f"{x:02X}" for x in SIGNAL)
    h = 0xCBF29CE484222325
    for byte in seal.encode("ascii"):
        h ^= byte
        h = (h * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
    return f"FLAG{{CM14_{h:016X}}}"


def decode(challenge: int, text: str) -> list[int]:
    r = (challenge >> 3) & 0x1F
    cases = []
    for ch in text:
        k = (ord(ch) - 0x21) ^ r
        cases.append(k)
        r = (r * 5 + k + 3) & 0x1F
    return cases


def _c(ch: str) -> int:
    return int(ch, 16)


def _with(ch: str, edit) -> str:
    return encode(_c(ch), edit(plan(_c(ch)))) + "\n"


def _guard(fn):
    """A wrong answer must really lose in the Python model. In the rare run where a variant happens to win
    (a wrong first r turns one command into another with the same effect), the plan without the final send
    is used instead, so the test never flakes."""
    def make(ch: str) -> str:
        text = fn(ch)
        body = text.rstrip("\n")
        if body and all(0x21 <= ord(x) <= 0x7E for x in body) and len(body) <= 96:
            if simulate(_c(ch), decode(_c(ch), body)) == (SIGNAL, False, True):
                return _with(ch, lambda p: p[:-1])
        return text
    return make


_WRONG = [
    # A plan for ANOTHER challenge (other start dials and another first r).
    lambda ch: encode(_c(ch), plan(_c(ch) ^ 0x01010101)) + "\n",
    # Not sent / something after the signal / sent twice.
    lambda ch: _with(ch, lambda p: p[:-1]),
    lambda ch: _with(ch, lambda p: p + [0]),
    lambda ch: _with(ch, lambda p: p + [31]),
    # A tripwire, a case the switch does not have (default), a case above 31.
    lambda ch: _with(ch, lambda p: [17] + p),
    lambda ch: _with(ch, lambda p: [13] + p),
    lambda ch: _with(ch, lambda p: p[:-1] + [21, 31]),
    lambda ch: _with(ch, lambda p: [0x20] + p),
    # Dial 0 one step too far.
    lambda ch: _with(ch, lambda p: p[:-1] + [0, 31]),
    # Characters encoded without the rolling r / with r = 0 / with the case number as the character offset.
    lambda ch: encode(_c(ch), plan(_c(ch)), rolling=False) + "\n",
    lambda ch: encode(_c(ch), plan(_c(ch)), r0=(((_c(ch) >> 3) & 0x1F) ^ 0x01)) + "\n",
    lambda ch: "".join(chr(0x21 + k) for k in plan(_c(ch))) + "\n",
    # Format (exit 2): a space, 97 commands, an empty line.
    "!! !\n",
    "!" * 97 + "\n",
    "\n",
]
WRONG = [_guard(w) if callable(w) else w for w in _WRONG]
