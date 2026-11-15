"""[Crackme 12] Reference charter generator (SPOILER). Interactive: the binary prints "CHALLENGE: XXXXXXXX".

12 bytes: version 2, expiry u16 (day | month << 5 | (year - 2020) << 9), rights u16, machine u32 (little-endian),
one free byte, CRC-16/CCITT (0x1021, init 0xFFFF) of bytes 0..9 big-endian. XOR with the xorshift32 keystream
seeded (machine ^ 0x5EED1234) | 1 (top byte of each step), then 20 symbols of the alphabet, 5 bits each.
Today = 2026-03-13 + (machine >> 8) % 300 days; expiry in [today, today + 365]. Rights = Ledger | Archive | Courier.
"""
import datetime
import struct

ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
RELEASE = datetime.date(2026, 3, 13)
LEDGER, ARCHIVE, COURIER, TRIAL, FORGE = 0x0002, 0x0020, 0x0100, 0x0001, 0x0008
ASKED = LEDGER | ARCHIVE | COURIER


def today_for(machine: int) -> datetime.date:
    return RELEASE + datetime.timedelta(days=(machine >> 8) % 300)


def keystream(machine: int, n: int):
    s = (machine ^ 0x5EED1234) | 1
    for _ in range(n):
        s ^= (s << 13) & 0xFFFFFFFF
        s ^= s >> 17
        s ^= (s << 5) & 0xFFFFFFFF
        yield s >> 24


def crc16_ccitt(data: bytes) -> int:
    crc = 0xFFFF
    for x in data:
        crc ^= x << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


def pack_date(y: int, m: int, d: int) -> int:
    return d | (m << 5) | ((y - 2020) << 9)


def encode(raw: bytes, pad: int = 0) -> str:
    bits = (int.from_bytes(raw, "big") << 4) | pad
    sym = "".join(ALPHABET[(bits >> (5 * (19 - i))) & 31] for i in range(20))
    return "GUILD-" + "-".join(sym[i:i + 5] for i in range(0, 20, 5))


def charter(machine: int, rights: int = ASKED, expiry=None, version: int = 2, owner=None, free: int = 0x5A,
            crc=None, scramble: bool = True, pad: int = 0) -> str:
    if expiry is None:
        t = today_for(machine) + datetime.timedelta(days=200)
        expiry = pack_date(t.year, t.month, t.day)
    body = struct.pack("<BHHIB", version, expiry, rights, machine if owner is None else owner, free)
    c = crc16_ccitt(body) if crc is None else crc(body)
    raw = body + struct.pack(">H", c)
    if scramble:
        raw = bytes(a ^ k for a, k in zip(raw, keystream(machine, 12)))
    return encode(raw, pad)


def answer_for(challenge: str) -> str:
    return charter(int(challenge, 16)) + "\n"


def expected_flag(challenge: str, answer: str) -> str:
    seal = f"cm12|{int(challenge, 16):08X}|{ASKED:04X}"
    h = 0xCBF29CE484222325
    for byte in seal.encode("ascii"):
        h ^= byte
        h = (h * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
    return f"FLAG{{CM12_{h:016X}}}"


def _expiry(days: int):
    def make(ch: str) -> str:
        t = today_for(int(ch, 16)) + datetime.timedelta(days=days)
        return charter(int(ch, 16), expiry=pack_date(t.year, t.month, t.day)) + "\n"
    return make


def _feb30(ch: str) -> str:
    t = today_for(int(ch, 16))
    return charter(int(ch, 16), expiry=pack_date(t.year + 1 if t.month > 2 else t.year, 2, 30)) + "\n"


def _m(ch: str) -> int:
    return int(ch, 16)


def _bad_crc(fn):
    """A charter whose checksum is fn(body); the free byte is changed until it differs from the real one."""
    def make(ch: str) -> str:
        for free in range(256):
            msg = charter(_m(ch), free=free, crc=fn)
            if msg != charter(_m(ch), free=free):
                return msg + "\n"
        raise AssertionError("no distinguishing free byte")
    return make


WRONG = [
    # Rights: everything, asked + Trial, asked + a bit that names nothing, one right missing, a wrong right.
    lambda ch: charter(_m(ch), rights=0xFFFF) + "\n",
    lambda ch: charter(_m(ch), rights=ASKED | TRIAL) + "\n",
    lambda ch: charter(_m(ch), rights=ASKED | 0x0004) + "\n",
    lambda ch: charter(_m(ch), rights=LEDGER | ARCHIVE) + "\n",
    lambda ch: charter(_m(ch), rights=LEDGER | ARCHIVE | FORGE) + "\n",
    # Expiry: yesterday, one day past the longest term, ten years, a date that does not exist.
    _expiry(-1),
    _expiry(366),
    _expiry(3650),
    _feb30,
    # Another machine (a charter issued elsewhere), owner field right but keystream of another machine.
    lambda ch: charter((_m(ch) + 1) & 0xFFFFFFFF) + "\n",
    lambda ch: charter(_m(ch), owner=(_m(ch) ^ 0x100)) + "\n",
    # Checksum off by one / little-endian / over all 12 bytes' worth (free byte left out); no scrambling.
    _bad_crc(lambda b: crc16_ccitt(b) ^ 1),
    _bad_crc(lambda b: int.from_bytes(crc16_ccitt(b).to_bytes(2, "big"), "little")),
    _bad_crc(lambda b: crc16_ccitt(b[:9])),
    _bad_crc(lambda b: crc16_ccitt(b) ^ 0xFFFF),
    lambda ch: charter(_m(ch), scramble=False) + "\n",
    # Old version.
    lambda ch: charter(_m(ch), version=1) + "\n",
    # Format (exit 2): padding bits set, a symbol outside the alphabet, wrong prefix, short.
    lambda ch: charter(_m(ch), pad=1) + "\n",
    lambda ch: charter(_m(ch))[:-1] + "0\n",
    lambda ch: "DOJO-" + charter(_m(ch))[6:] + "\n",
    "GUILD-AAAAA-AAAAA\n",
]
