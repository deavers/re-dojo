"""[Crackme 19] Reference solution (SPOILER): follow the instructions that really run, then recover the key.

kCheck is read from crackme19_crooked_corridor.cpp (in a real binary: dump the page or the array in .rdata). A
straight-through disassembly goes wrong in four places per character: EB 02 jumps into the immediate of a
48 B9 (mov rcx, imm64) whose bytes are the real xor edx, k; xor ecx, ecx / jz / jnz skip a junk E9; xor ecx, ecx
/ jz skips a junk E8; EB FF jumps into its own second byte (FF C1 inc ecx, then FF C9 dec ecx).
What runs per character i:  edx = key[i] ^ k;  edx += acc;  edx ^= e;  misses |= edx;
acc = ((acc ^ key[i]) * 0x2F) + key[i]. The verdict (misses == 0) comes once at the end.
This solver is a small emulator, so it only ever decodes the bytes execution reaches (that is the "right"
disassembly). It recovers the key character by character: with characters 0 .. i-1 fixed, the right key[i] is
the one whose value OR-ed into the miss register at block i is zero - what a debugger shows at that instruction.
"""
import re
import struct
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "crackme19_crooked_corridor.cpp"
KEY_ADDR = 0x10000
M32, M64 = 0xFFFFFFFF, 0xFFFFFFFFFFFFFFFF
LENGTH = 12


def blob() -> bytes:
    body = re.search(r"kCheck\[\]\s*=\s*\{(.*?)\};", SRC.read_text(encoding="utf-8"), re.S).group(1)
    code = bytearray(int(x, 16) for x in re.findall(r"0x[0-9A-Fa-f]{2}", body))
    code[2:10] = struct.pack("<Q", KEY_ADDR)
    return bytes(code)


def run(code: bytes, key: bytes) -> tuple[int, list[int]]:
    """Executes the check; returns eax and the values OR-ed into r9d, in order."""
    r = [0] * 16
    zf = False
    rip = 0
    ors = []
    for _ in range(10000):
        b = code[rip]
        rex = 0
        if 0x40 <= b <= 0x4F:
            rex, rip = b, rip + 1
            b = code[rip]
        rb, rr = (8 if rex & 1 else 0), (8 if rex & 4 else 0)
        if b == 0xC3:
            return r[0] & M32, ors
        if b == 0x90:
            rip += 1
        elif 0xB8 <= b <= 0xBF:
            if rex & 8:
                r[(b - 0xB8) | rb] = struct.unpack_from("<Q", code, rip + 1)[0]
                rip += 9
            else:
                r[(b - 0xB8) | rb] = struct.unpack_from("<I", code, rip + 1)[0]
                rip += 5
        elif b in (0x01, 0x09, 0x31, 0x89):          # op r/m32, r32 (register form only)
            m = code[rip + 1]
            assert m >> 6 == 3
            dst, src = (m & 7) | rb, ((m >> 3) & 7) | rr
            a, s = r[dst] & M32, r[src] & M32
            if b == 0x09 and dst == 9:
                ors.append(s)
            res = {0x01: a + s, 0x09: a | s, 0x31: a ^ s, 0x89: s}[b] & M32
            r[dst] = res
            zf = res == 0 if b != 0x89 else zf
            rip += 2
        elif b == 0x0F and code[rip + 1] == 0xB6:     # movzx r32, byte [base + disp8]
            m = code[rip + 2]
            assert m >> 6 == 1
            addr = (r[(m & 7) | rb] + struct.unpack_from("<b", code, rip + 3)[0]) & M64
            r[((m >> 3) & 7) | rr] = key[addr - KEY_ADDR]
            rip += 4
        elif b == 0x81:                               # op r/m32, imm32 (register form)
            m = code[rip + 1]
            assert m >> 6 == 3 and (m >> 3) & 7 == 6
            dst = (m & 7) | rb
            r[dst] = (r[dst] ^ struct.unpack_from("<I", code, rip + 2)[0]) & M32
            zf = r[dst] == 0
            rip += 6
        elif b == 0x6B:                               # imul r32, r/m32, imm8
            m = code[rip + 1]
            assert m >> 6 == 3
            r[((m >> 3) & 7) | rr] = (r[(m & 7) | rb] * struct.unpack_from("<b", code, rip + 2)[0]) & M32
            rip += 3
        elif b == 0xFF:                               # inc / dec r32
            m = code[rip + 1]
            assert m >> 6 == 3 and (m >> 3) & 7 in (0, 1)
            dst = (m & 7) | rb
            r[dst] = (r[dst] + (1 if (m >> 3) & 7 == 0 else -1)) & M32
            zf = r[dst] == 0
            rip += 2
        elif b == 0xEB:
            rip += 2 + struct.unpack_from("<b", code, rip + 1)[0]
        elif b in (0x74, 0x75):
            take = zf if b == 0x74 else not zf
            rip += 2 + (struct.unpack_from("<b", code, rip + 1)[0] if take else 0)
        else:
            raise ValueError(f"unexpected opcode {b:02X} at +{rip:#x}")
    raise RuntimeError("no ret")


def key() -> str:
    code = blob()
    found = bytearray(b"A" * LENGTH)
    for i in range(LENGTH):
        for c in range(33, 127):
            found[i] = c
            if run(code, bytes(found))[1][i] == 0:
                break
        else:
            raise ValueError(f"no character fits position {i}")
    assert run(code, bytes(found))[0] == 0
    return found.decode()


def answer() -> str:
    return key() + "\n"


_K = key()
WRONG = [
    # Last character off by one.
    _K[:-1] + chr(ord(_K[-1]) + 1) + "\n",
    # First character off by one: the accumulator carries it into every later check.
    chr(ord(_K[0]) + 1) + _K[1:] + "\n",
    # Two middle characters swapped.
    _K[:5] + _K[6] + _K[5] + _K[7:] + "\n",
    # Reversed and lower case.
    _K[::-1] + "\n",
    _K.lower() + "\n",
    # Eleven characters: wrong length (exit 2).
    _K[:11] + "\n",
]
