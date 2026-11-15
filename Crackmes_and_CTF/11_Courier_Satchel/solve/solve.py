"""[Crackme 11] Reference message builder (SPOILER). Interactive: the binary prints "CHALLENGE: XXXXXXXX".

Message: version 0x03, then records (type, length, value) in ascending type order:
  0x01 courier = challenge (u32 little-endian), 0x02 town = TOWNS[(courier >> 5) % 7],
  0x04 cargo = nested (0x41, 3, item, qty u16 little-endian) for each manifest line,
  0xFF seal = Adler-32 (mod 65521) of all bytes before the seal record, u32 big-endian, last.
"""
import struct
import zlib

TOWNS = ["Ashford", "Brindle", "Coldwater", "Dunmere", "Eastvale", "Foxhollow", "Greymoor"]
MANIFEST = [(0x13, 40), (0x2A, 7), (0x37, 300)]


def rec(t: int, value: bytes) -> bytes:
    return bytes([t, len(value)]) + value


def adler32(data: bytes, start: int = 1) -> int:
    a, b = start, 0
    for x in data:
        a = (a + x) % 65521
        b = (b + a) % 65521
    return (b << 16) | a


def cargo(lines) -> bytes:
    return b"".join(rec(0x41, struct.pack("<BH", i, q)) for i, q in lines)


def build(courier: int, town: str | None = None, lines=None, version: int = 3, extra: bytes = b"",
          seal=None, order=None, note: bytes | None = None) -> str:
    town = TOWNS[(courier >> 5) % 7] if town is None else town
    parts = {
        0x01: rec(0x01, struct.pack("<I", courier)),
        0x02: rec(0x02, town.encode("ascii")),
        0x04: rec(0x04, cargo(MANIFEST if lines is None else lines)),
    }
    if note is not None:
        parts[0x03] = rec(0x03, note)
    body = bytes([version]) + b"".join(parts[t] for t in (order or sorted(parts))) + extra
    s = adler32(body) if seal is None else seal(body)
    return (body + rec(0xFF, struct.pack(">I", s))).hex().upper()


def answer_for(challenge: str) -> str:
    return build(int(challenge, 16)) + "\n"


def expected_flag(challenge: str, answer: str) -> str:
    courier = int(challenge, 16)
    seal = f"cm11|{courier:08X}|{TOWNS[(courier >> 5) % 7]}|{sum(q for _, q in MANIFEST)}"
    h = 0xCBF29CE484222325
    for byte in seal.encode("ascii"):
        h ^= byte
        h = (h * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
    return f"FLAG{{CM11_{h:016X}}}"


def _town_shift(ch: str) -> str:
    c = int(ch, 16)
    return build(c, town=TOWNS[((c >> 5) + 1) % 7]) + "\n"


def _bad_seal(fn):
    """A message sealed with fn(body) instead of Adler-32; a note record is added until the two differ."""
    def make(ch: str) -> str:
        for n in range(256):
            msg = build(int(ch, 16), seal=fn, note=bytes([n]))
            if msg != build(int(ch, 16), note=bytes([n])):
                return msg + "\n"
        raise AssertionError("no distinguishing note")
    return make


assert adler32(b"Wikipedia") == zlib.adler32(b"Wikipedia") == 0x11E60398  # own Adler-32 matches zlib

WRONG = [
    # A valid message for ANOTHER courier (seal recomputed): one recorded message is not a builder.
    lambda ch: build((int(ch, 16) + 0x20) & 0xFFFFFFFF) + "\n",
    # Town for the next index.
    _town_shift,
    # Seal off by one / little-endian / over the wrong range (seal header included) / a = 0 / CRC-32.
    _bad_seal(lambda b: (adler32(b) + 1) & 0xFFFFFFFF),
    _bad_seal(lambda b: int.from_bytes(adler32(b).to_bytes(4, "big"), "little")),
    _bad_seal(lambda b: adler32(b + bytes([0xFF, 0x04]))),
    _bad_seal(lambda b: adler32(b, start=0)),
    _bad_seal(zlib.crc32),
    # Cargo: one quantity off, one line missing, an extra unlisted item, a line twice.
    lambda ch: build(int(ch, 16), lines=[(0x13, 40), (0x2A, 7), (0x37, 301)]) + "\n",
    lambda ch: build(int(ch, 16), lines=[(0x13, 40), (0x37, 300)]) + "\n",
    lambda ch: build(int(ch, 16), lines=MANIFEST + [(0x50, 1)]) + "\n",
    lambda ch: build(int(ch, 16), lines=MANIFEST + [(0x2A, 7)]) + "\n",
    # Cargo order does not matter, but the records' order does.
    lambda ch: build(int(ch, 16), order=[0x02, 0x01, 0x04]) + "\n",
    # Old version byte.
    lambda ch: build(int(ch, 16), version=2) + "\n",
    # A record after the seal.
    lambda ch: build(int(ch, 16)) + "030100\n",
    # Malformed (exit 2): unknown top-level type, duplicate type, item record at the top level,
    # a record that runs past the end, not hex, odd digit count.
    lambda ch: build(int(ch, 16), extra=rec(0x05, b"\x00")) + "\n",
    lambda ch: build(int(ch, 16), extra=rec(0x04, cargo(MANIFEST))) + "\n",
    lambda ch: build(int(ch, 16), extra=rec(0x41, struct.pack("<BH", 0x13, 40))) + "\n",
    lambda ch: build(int(ch, 16))[:-2] + "\n",
    "ZZ\n",
    "030\n",
]
