"""[Lab 21] Reference solution (SPOILER). Stdin for lab21_stable_aob: mode 1, menu 5, the signature.

The ammo write is 89 81 <disp32> (mov [rcx+disp], eax); disp is 0x11C in 1.0 and 0x124 in 1.1, so its low byte
must be a wildcard. The same store shape exists for health (followed by jg, 7F) and score (preceded by add, 03 C2):
the ammo store is the only one preceded by sub (2B C2) and followed by test / jns (85 C0 79). The jns distance
differs (0A / 0B). Signature: 2B C2 89 81 ?? 01 00 00 85 C0 79 ?? with +2 (the store starts two bytes in).
"""
import re
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "lab21_core.hpp"


def _submit(sig: str) -> str:
    return f"1\n5\n{sig}\n"


def answer() -> str:
    return _submit("2B C2 89 81 ?? 01 00 00 85 C0 79 ?? +2")


def _images() -> list[bytes]:
    text = SRC.read_text(encoding="utf-8")
    out = []
    for name in ("kBuild10", "kBuild11"):
        body = re.search(name + r"\[\] = \{(.*?)\n\};", text, re.S).group(1)
        out.append(bytes(int(x, 16) for x in re.findall(r"0x([0-9A-F]{2})\b", re.sub(r"//.*", "", body))))
    return out


# Sanity check of the reference against the images, independent of the C++ matcher.
_A, _B = _images()
assert len(re.findall(rb"(?=\x2B\xC2\x89\x81.\x01\x00\x00\x85\xC0\x79.)", _A, re.S)) == 1
assert len(re.findall(rb"(?=\x2B\xC2\x89\x81.\x01\x00\x00\x85\xC0\x79.)", _B, re.S)) == 1

WRONG = [
    # Exact bytes of build 1.0 (no wildcard): nothing in 1.1.
    _submit("89 81 1C 01 00 00 85 C0 79 0A"),
    # Store only, displacement wildcarded: health, score and ammo stores all match.
    _submit("89 81 ?? ?? ?? ??"),
    # Store + test: health and ammo both match.
    _submit("89 81 ?? 01 00 00 85 C0"),
    # Store + test + jns: score and ammo both match.
    _submit("89 81 ?? 01 00 00 85 C0 79"),
    # Unique in both builds, but it points at the load (mov eax, [rcx+ammo]), not at the write.
    _submit("8B 81 ?? 01 00 00 2B C2 89 81 ?? 01 00 00 85 C0 79"),
    # The reference pattern with the wrong offset (+0: the sub).
    _submit("2B C2 89 81 ?? 01 00 00 85 C0 79 ??"),
    # The jns distance of build 1.0 fixed: nothing in 1.1.
    _submit("2B C2 89 81 ?? 01 00 00 85 C0 79 0A +2"),
    # The 1.0 prologue as an anchor: build 1.1 has no rbx save.
    _submit("48 89 5C 24 08 8B 81 ?? 01 00 00 2B C2 89 81 +13"),
    # All wildcards: matches everywhere.
    _submit("?? ?? ?? ?? ?? ?? ?? ??"),
    # Malformed: too short, a bad token, something after the offset (exit 2).
    _submit("89 81 ??"),
    _submit("89 81 ZZ 01 00 00"),
    _submit("2B C2 89 81 ?? 01 00 00 85 C0 79 ?? +2 90"),
]
