"""[Lab 36] Reference solution (SPOILER). The checker prints CHALLENGE: <install id>; the answer is an archive for
that install id, as hex.

Format (lab36_core.hpp): header "DPAK", u16 version 2, u16 count 5, u32 TOC offset, u32 install id; entry data;
TOC of 0x20-byte records: char[20] name, u32 offset, u32 size, u32 FNV-1a 32 of the plain data. Each entry is
XOR-ed with xorshift32 seeded by FNV-1a 32(name) ^ install id, byte = bits 16..23. The new settings.ini is longer
than the shipped one, so the archive has to be packed again: every later entry moves, the TOC changes (offset,
size, checksum). This reference repacks in order; appending the new data after the TOC and pointing the record
at it is also accepted. The shipped files are read from lab36_core.hpp - nothing is hard-coded here. The game's
own installer packs every slot with its build-time size (settings.ini: 41 bytes), so in its own slot it never
packs the legend for you: the grown entry has to be built by hand. (Swapping the name pointers in kShipped makes it
pack a longer slot under the settings name; finishing the legend from that still takes an appended record and the
TOC - a known exception, guide section 6.)
"""
import re
import struct
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "lab36_core.hpp"
M32 = 0xFFFFFFFF
LEGEND = "difficulty=legend\nhardcore=1\nlanguage=en\ndevmenu=1\n"


def shipped() -> list[tuple[str, bytes]]:
    text = SRC.read_text(encoding="utf-8")
    body = re.search(r"kShipped = \{\{(.*?)\}\};", text, re.S).group(1)
    pairs = re.findall(r'\{"([^"]+)", (k\w+)\}', body)

    def literal(ident: str) -> bytes:
        d = re.search(r"inline constexpr char " + ident + r'\[\] = "((?:[^"\\]|\\.)*)";', text).group(1)
        return d.encode().decode("unicode_escape").encode("latin-1")

    return [(n, literal(i)) for n, i in pairs]


def fnv32(data: bytes) -> int:
    h = 0x811C9DC5
    for c in data:
        h = ((h ^ c) * 0x01000193) & M32
    return h


def crypt(data: bytes, name: str, install: int) -> bytes:
    s = (fnv32(name.encode()) ^ install) or 1
    out = bytearray()
    for c in data:
        s ^= (s << 13) & M32
        s ^= s >> 17
        s ^= (s << 5) & M32
        out.append(c ^ ((s >> 16) & 0xFF))
    return bytes(out)


def pack(install: int, files: list[tuple[str, bytes]], *, version: int = 2, key_install: int | None = None,
         stale_check: bool = False, count: int | None = None) -> bytes:
    """Packs entries in order with the TOC at the end. key_install encrypts with another id (header keeps install)."""
    ki = install if key_install is None else key_install
    data, recs = b"", []
    for name, plain in files:
        recs.append((name, 0x10 + len(data), len(plain), fnv32(plain)))
        data += crypt(plain, name, ki)
    toc = 0x10 + len(data)
    header = b"DPAK" + struct.pack("<HHII", version, len(files) if count is None else count, toc, install)
    table = b""
    originals = dict(shipped())
    for name, off, size, chk in recs:
        if stale_check:
            chk = fnv32(originals.get(name, b""))
        table += name.encode().ljust(20, b"\0") + struct.pack("<III", off, size, chk)
    return header + data + table


def with_settings(text: str) -> list[tuple[str, bytes]]:
    return [(n, text.encode() if n == "settings.ini" else d) for n, d in shipped()]


def hexdump(data: bytes) -> str:
    return " ".join(f"{b:02X}" for b in data) + "\n"


def answer_for(challenge: str) -> str:
    return hexdump(pack(int(challenge), with_settings(LEGEND)))


def fnv64(text: str) -> int:
    h = 0xCBF29CE484222325
    for c in text.encode("utf-8"):
        h = ((h ^ c) * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
    return h


def expected_flag(challenge: str, payload: str) -> str:
    seal = f"lab36|{int(challenge)}|devmenu=1|difficulty=legend|hardcore=1|language=en"
    return "FLAG{LAB36_%016X}" % fnv64(seal)


def _reordered() -> str:
    return "devmenu=1\nlanguage=en\nhardcore=1\ndifficulty=legend\n"


def _xor_swapped(c: str) -> str:
    a, b = LEGEND.encode(), _reordered().encode()
    raw = bytearray(pack(int(c), with_settings(LEGEND)))
    rec = struct.unpack_from("<I", raw, 0x08)[0] + 2 * 0x20
    off, size = struct.unpack_from("<II", raw, rec + 0x14)
    raw[off:off + size] = bytes(x ^ p ^ q for x, p, q in zip(raw[off:off + size], a, b))
    struct.pack_into("<I", raw, rec + 0x1C, fnv32(b))
    return "installed " + a.hex() + "\n" + hexdump(bytes(raw))


NEAR = LEGEND.replace("devmenu=1", "devmenu=0")
SHIPPED_SETTINGS = 41  # the installer packs the settings slot with its build-time size, whatever the text says


def _near_flip(c: str) -> str:
    # A near-legend written over the settings literal in memory; the installer packs only its first 41 bytes. The
    # known plaintext of that entry lets the bytes be turned into the legend's by XOR and the TOC checksum fixed -
    # but only 41 of them: the legend needs 51, so the entry has to grow.
    packed = NEAR[:SHIPPED_SETTINGS].encode()
    want = LEGEND[:SHIPPED_SETTINGS].encode()
    raw = bytearray(pack(int(c), with_settings(packed.decode())))
    rec = struct.unpack_from("<I", raw, 0x08)[0] + 2 * 0x20
    off, size = struct.unpack_from("<II", raw, rec + 0x14)
    raw[off:off + size] = bytes(x ^ p ^ q for x, p, q in zip(raw[off:off + size], packed, want))
    struct.pack_into("<I", raw, rec + 0x1C, fnv32(want))
    return "installed " + packed.hex() + "\n" + hexdump(bytes(raw))


def _near_size_bumped(c: str) -> str:
    # The same game-packed archive with the settings size in the TOC raised to 51 (it then reads 10 bytes of the
    # next entry) and the checksum fixed for what that decrypts to: not the legend.
    packed = NEAR[:SHIPPED_SETTINGS].encode()
    raw = bytearray(pack(int(c), with_settings(packed.decode())))
    rec = struct.unpack_from("<I", raw, 0x08)[0] + 2 * 0x20
    off = struct.unpack_from("<I", raw, rec + 0x14)[0]
    struct.pack_into("<I", raw, rec + 0x18, len(LEGEND))
    plain = crypt(bytes(raw[off:off + len(LEGEND)]), "settings.ini", int(c))
    struct.pack_into("<I", raw, rec + 0x1C, fnv32(plain))
    return "installed " + packed.hex() + "\n" + hexdump(bytes(raw))


def _other_file_changed(c: str) -> str:
    files = with_settings(LEGEND)
    files[3] = (files[3][0], files[3][1].replace(b"tower", b"Tower"))
    return hexdump(pack(int(c), files))


def _duplicate_entry(c: str) -> str:
    # The shipped archive plus a second settings.ini record appended after the TOC (count 6).
    files = shipped() + [("settings.ini", LEGEND.encode())]
    return hexdump(pack(int(c), files, count=6))


def _settings_overlap_toc(c: str) -> str:
    raw = bytearray(pack(int(c), with_settings(LEGEND)))
    toc = struct.unpack_from("<I", raw, 0x08)[0]
    struct.pack_into("<I", raw, toc + 2 * 0x20 + 0x14, toc - 4)  # settings data reaches into the TOC
    return hexdump(bytes(raw))


WRONG = [
    # The archive as installed: it loads, but the settings are the shipped ones.
    lambda c: hexdump(pack(int(c), shipped())),
    # New settings, checksum in the TOC left at the shipped value.
    lambda c: hexdump(pack(int(c), with_settings(LEGEND), stale_check=True)),
    # Encrypted with the keystream of another install id.
    lambda c: hexdump(pack(int(c), with_settings(LEGEND), key_install=int(c) ^ 1)),
    # A correct archive for another install id.
    lambda c: hexdump(pack(int(c) ^ 4, with_settings(LEGEND))),
    # An older version number.
    lambda c: hexdump(pack(int(c), with_settings(LEGEND), version=1)),
    # Only part of the legend (no developer menu) and the legend plus an extra key.
    lambda c: hexdump(pack(int(c), with_settings("difficulty=legend\nhardcore=1\nlanguage=en\n"))),
    lambda c: hexdump(pack(int(c), with_settings(LEGEND + "cheats=1\n"))),
    # The value above the goal: hardcore=2.
    lambda c: hexdump(pack(int(c), with_settings(LEGEND.replace("hardcore=1", "hardcore=2")))),
    # The legend text written over the settings.ini literal in memory, then the game's own Install packs it: the
    # archive is exactly what the installer wrote ("installed" line = what this run's installer packed). The real
    # installer packs only 41 bytes (see _near_flip); a full legend needs its size patched in the code (or the
    # settings name moved to a longer slot), and then the installer's mark still rejects it.
    lambda c: "installed " + LEGEND.encode().hex() + "\n" + hexdump(pack(int(c), with_settings(LEGEND))),
    # The same with the lines in another order (the literal can hold any order the legend allows).
    lambda c: ("installed " + _reordered().encode().hex() + "\n"
               + hexdump(pack(int(c), with_settings(_reordered())))),
    # The game packed the legend; the known plaintext of that entry gives its keystream, so the lines are swapped by
    # XOR (same length) and the TOC checksum fixed - the same settings in another order, still the installer's.
    _xor_swapped,
    # A near-legend in the literal, the game packs it (41 bytes only), bytes flipped by XOR / the TOC size raised.
    _near_flip,
    _near_size_bumped,
    # Another file changed (with its checksum fixed): every other file must stay as shipped.
    _other_file_changed,
    # A second settings.ini record next to the shipped one.
    _duplicate_entry,
    # Settings data overlapping the TOC.
    _settings_overlap_toc,
    # Not hex (exit 2) and an empty answer (exit 2).
    "DPAK is not hex\n",
    "\n",
]
