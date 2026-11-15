"""[Lab 42] Reference solution (SPOILER). The selftest prints CHALLENGE: <seed>; the answer is Cheat Engine-like
pokes into g_Renderer.

The renderer stores only viewProj at +0x10: 16 floats, column-major (element row r, column c at index c * 4 + r).
Read the Shade's position (the entity with kind 2, not drawn), project it: clip = M * (x, y, z, 1), divide by w,
screenX = (ndc.x + 1) / 2 * 1280, screenY = (1 - ndc.y) / 2 * 720, depth = clip.w. Write the marker (overlay
+0x50: f32 x, f32 y at +0x54, f32 depth at +0x58, u32 shown at +0x5C = 1). Here the scene is rebuilt from the seed exactly as lab42_core.hpp does
it (double math, then float32), which stands in for reading the floats from memory.
"""
import math
import struct

W, H, FOCAL, NEAR, FAR = 1280, 720, 1.5, 0.1, 1000.0
M32 = 0xFFFFFFFF


def f32(x: float) -> float:
    return struct.unpack("<f", struct.pack("<f", x))[0]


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

    def uniform(self, lo: float, hi: float) -> float:
        return lo + (hi - lo) * ((self.next() & 0xFFFFFF) / 16777216.0)


def normalize(v):
    n = math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2])
    return (v[0] / n, v[1] / n, v[2] / n)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def scene(seed: int):
    rng = Rng(seed)
    eye = (rng.uniform(-50.0, 50.0), rng.uniform(2.0, 20.0), rng.uniform(-50.0, 50.0))
    fwd = [rng.uniform(-1.0, 1.0), rng.uniform(-0.3, 0.1), rng.uniform(-1.0, 1.0)]
    if abs(fwd[0]) + abs(fwd[2]) < 0.25:
        fwd[2] = 1.0
    f = normalize(fwd)
    r = normalize(cross(f, (0.0, 1.0, 0.0)))
    u = cross(r, f)
    aspect = W / H
    view = [[r[0], r[1], r[2], -dot(r, eye)], [u[0], u[1], u[2], -dot(u, eye)],
            [-f[0], -f[1], -f[2], dot(f, eye)], [0.0, 0.0, 0.0, 1.0]]
    proj = [[FOCAL / aspect, 0.0, 0.0, 0.0], [0.0, FOCAL, 0.0, 0.0],
            [0.0, 0.0, (FAR + NEAR) / (NEAR - FAR), 2.0 * FAR * NEAR / (NEAR - FAR)], [0.0, 0.0, -1.0, 0.0]]
    vp = [0.0] * 16
    for row in range(4):
        for col in range(4):
            s = 0.0
            for k in range(4):
                s += proj[row][k] * view[k][col]
            vp[col * 4 + row] = f32(s)
    pos = []
    for _ in range(8):
        nx = rng.uniform(-0.8, 0.8)
        t = rng.uniform(-1.0, 1.0)  # |ndc.y| >= 0.05: an unflipped y is never within the tolerance
        ny = -0.05 + 0.65 * t if t < 0.0 else 0.05 + 0.65 * t
        d = rng.uniform(8.0, 80.0)
        sx, sy = nx * d * aspect / FOCAL, ny * d / FOCAL
        pos.append(tuple(f32(eye[i] + f[i] * d + r[i] * sx + u[i] * sy) for i in range(3)))
    return vp, pos, rng.next() % 8


def project(vp, p, *, transposed=False, divide=True, flip=True):
    m = (lambda row, col: vp[row * 4 + col]) if transposed else (lambda row, col: vp[col * 4 + row])
    clip = [m(row, 0) * p[0] + m(row, 1) * p[1] + m(row, 2) * p[2] + m(row, 3) for row in range(4)]
    w = clip[3] if divide else 1.0
    x = (clip[0] / w + 1.0) * 0.5 * W
    y = ((1.0 - clip[1] / w) if flip else (clip[1] / w + 1.0)) * 0.5 * H
    return x, y, clip[3]


def marker(x: float, y: float, depth: float, shown: bool = True) -> str:
    return (f"poke 0x50 f32 {x!r}\npoke 0x54 f32 {y!r}\npoke 0x58 f32 {depth!r}\n"
            + ("poke 0x5C u32 1\n" if shown else ""))


def answer_for(challenge: str) -> str:
    vp, pos, shade = scene(int(challenge))
    return marker(*project(vp, pos[shade]))


def fnv1a64(text: str) -> int:
    h = 0xCBF29CE484222325
    for c in text.encode("utf-8"):
        h = ((h ^ c) * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
    return h


def expected_flag(challenge: str, payload: str) -> str:
    seed = int(challenge)
    return "FLAG{LAB42_%016X}" % fnv1a64(f"lab42|{seed}|{300 + scene(seed)[2]}")


def _variant(c: str, **kw) -> str:
    vp, pos, shade = scene(int(c))
    return marker(*project(vp, pos[shade], **kw))


def _hidden(c: str) -> str:
    vp, pos, shade = scene(int(c))
    return marker(*project(vp, pos[shade]), shown=False)


def _lantern(c: str) -> str:
    vp, pos, shade = scene(int(c))
    return marker(*project(vp, pos[(shade + 1) % 8]))


def _off_by_two(c: str) -> str:
    vp, pos, shade = scene(int(c))
    x, y, depth = project(vp, pos[shade])
    return marker(x + 2.0, y, depth)


def _wrong_depth(c: str) -> str:
    vp, pos, shade = scene(int(c))
    x, y, depth = project(vp, pos[shade])
    return marker(x, y, depth + 1.0)


def _moved_shade(c: str) -> str:
    # Move the Shade one unit and mark the new place: the scene changed.
    vp, pos, shade = scene(int(c))
    p = (pos[shade][0] + 1.0, pos[shade][1], pos[shade][2])
    off = 0x60 + 0x20 * shade + 0x08
    return f"poke {hex(off)} f32 {p[0]!r}\n" + marker(*project(vp, p))


def _shade_flagged(c: str) -> str:
    vp, pos, shade = scene(int(c))
    return f"poke {hex(0x60 + 0x20 * shade + 0x18)} u32 1\n" + marker(*project(vp, pos[shade]))


def _shade_kind(c: str) -> str:
    vp, pos, shade = scene(int(c))
    return f"poke {hex(0x60 + 0x20 * shade + 0x04)} u32 1\n" + marker(*project(vp, pos[shade]))


def _edited_matrix(c: str) -> str:
    # Change one matrix element and mark the Shade as projected by the edited matrix.
    vp, pos, shade = scene(int(c))
    vp2 = list(vp)
    vp2[12] = f32(vp2[12] + 1.0)
    return f"poke 0x40 f32 {vp2[12]!r}\n" + marker(*project(vp2, pos[shade]))


WRONG = [
    # The matrix read as row-major (transposed).
    lambda c: _variant(c, transposed=True),
    # No divide by w.
    lambda c: _variant(c, divide=False),
    # Screen y not flipped (origin bottom-left).
    lambda c: _variant(c, flip=False),
    # The marker on a lantern instead of the Shade.
    _lantern,
    # Right place, marker never shown.
    _hidden,
    # The answer of another run (seed ^ 2; seed and seed ^ 1 share a scene).
    lambda c: answer_for(str(int(c) ^ 2)),
    # Two pixels off.
    _off_by_two,
    # The scene itself changed so that the marker fits: Shade moved, or the matrix edited.
    _moved_shade,
    _edited_matrix,
    # The Shade's flags or kind changed (flags |= 1 makes an unchecked renderer draw it), marker right.
    _shade_flagged,
    _shade_kind,
    # Shown, but the marker left at (0, 0).
    "poke 0x5C u32 1\n",
    # Right place on screen, depth 1.0 off.
    _wrong_depth,
    # Malformed command and an address past the renderer (exit 2).
    "poke 0x50 float 1.0\n",
    "poke 0x160 f32 1.0\n",
]
