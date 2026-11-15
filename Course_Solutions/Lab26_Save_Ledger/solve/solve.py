"""[Lab 26] Reference solution (SPOILER). The checker prints CHALLENGE: <session>; the answer is a save file
for that session, as hex.

Format (lab26_core.hpp): "PLGR", u16 version 3, u16 header size 0x18, u32 session, u32 payload size 0x20,
u32 CRC32 over the whole file with the CRC field zeroed, u32 reserved; then the 0x20-byte payload XOR-ed with a
keystream: xorshift32 seeded with session * 0x9E3779B1 + 0x7F4A7C15, one byte (bits 8..15) per step.
Payload: u32 gold, u16 level, u16 hp, u32 flags, u32 playtime, char[16] name. The legend: gold 1000000, level 50,
flags 0x09 (King's favour 0x01 + Sky Key 0x08, curse 0x04 cleared). In the game: write the ledger, decode the
payload, change the fields, encode it again, fix the CRC, read the ledger in the same session.
"""
import struct
import zlib

M32 = 0xFFFFFFFF


def keystream(session: int) -> bytes:
    s = (session * 0x9E3779B1 + 0x7F4A7C15) & M32 or 1
    out = bytearray()
    for _ in range(0x20):
        s ^= (s << 13) & M32
        s ^= s >> 17
        s ^= (s << 5) & M32
        out.append((s >> 8) & 0xFF)
    return bytes(out)


def save(session: int, gold: int = 1000000, level: int = 50, flags: int = 0x09, *, version: int = 3,
         encrypt: bool = True, fix_crc: bool = True, crc_plain: bool = False) -> bytes:
    plain = struct.pack("<IHHII16s", gold, level, 100, flags, 600, b"Pilgrim")
    ks = keystream(session)
    stored = bytes(p ^ k for p, k in zip(plain, ks)) if encrypt else plain
    header = b"PLGR" + struct.pack("<HHIIII", version, 0x18, session, 0x20, 0, 0)
    body = header + stored
    if fix_crc:
        crc = zlib.crc32(header + (plain if crc_plain else stored)) & M32
    else:
        # CRC of the untouched save (gold 120, level 3, favour + curse): the fields change, the CRC does not.
        crc = struct.unpack_from("<I", save(session, 120, 3, 0x05), 0x10)[0]
    return body[:0x10] + struct.pack("<I", crc) + body[0x14:]


def hexdump(data: bytes) -> str:
    return " ".join(f"{b:02X}" for b in data) + "\n"


def answer_for(challenge: str) -> str:
    return hexdump(save(int(challenge)))


def fnv1a64(text: str) -> int:
    h = 0xCBF29CE484222325
    for c in text.encode("utf-8"):
        h = ((h ^ c) * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
    return h


def expected_flag(challenge: str, payload: str) -> str:
    return "FLAG{LAB26_%016X}" % fnv1a64(f"lab26|{int(challenge)}|1000000|50|9")


WRONG = [
    # The untouched save of a new game: it loads, but there is no legend.
    lambda c: hexdump(save(int(c), 120, 3, 0x05)),
    # What the game itself writes after the hero was edited in memory to the legend: gold and level capped
    # (9999, 20), favour + Sky Key kept - it loads, but there is no legend. Then each goal alone with the other
    # field exactly at its cap.
    lambda c: hexdump(save(int(c), 9999, 20, 0x09)),
    lambda c: hexdump(save(int(c), 9999, 50, 0x09)),
    lambda c: hexdump(save(int(c), 1000000, 20, 0x09)),
    # Fields changed, CRC left as it was.
    lambda c: hexdump(save(int(c), fix_crc=False)),
    # CRC computed over the plain payload instead of the bytes in the file.
    lambda c: hexdump(save(int(c), crc_plain=True)),
    # Payload written without the keystream (CRC fixed for those bytes).
    lambda c: hexdump(save(int(c), encrypt=False)),
    # An older version number on an otherwise correct save.
    lambda c: hexdump(save(int(c), version=2)),
    # A correct save for another session.
    lambda c: hexdump(save(int(c) ^ 2)),
    # Gold above the goal.
    lambda c: hexdump(save(int(c), gold=1000001)),
    # Curse kept (flags 0x0D) and an extra bit set (flags 0x0B).
    lambda c: hexdump(save(int(c), flags=0x0D)),
    lambda c: hexdump(save(int(c), flags=0x0B)),
    # Level one short.
    lambda c: hexdump(save(int(c), level=49)),
    # Truncated by one byte.
    lambda c: hexdump(save(int(c))[:-1]),
    # Not hex (exit 2) and an empty answer (exit 2).
    "PLGR is not hex\n",
    "\n",
]
