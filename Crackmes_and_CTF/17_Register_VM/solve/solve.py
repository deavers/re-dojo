"""[Crackme 17] Reference solution (SPOILER): dump the bytecode, disassemble it, invert the checks.

The program is read from kProgram in crackme17_register_vm.cpp (in a real binary: dump the array from .rdata).
Each check is  r0 = input[i]; r0 ^= k; r0 += acc; r0 ^= e; err |= r0  -> r0 must be 0, so input[i] = (e - acc) ^ k,
and then the accumulator absorbs the character: acc = ((acc + input[i]) * 2) ^ input[i]. acc is never reset to a
constant, so character i can only be recovered after characters 0 .. i-1. There is no early exit: every block
runs, the errors are OR-ed into one register and the single verdict (err == 0) comes at the end.
The solver does not hard-code that: it tracks which register holds a value derived from an input byte,
records the operations applied to it, and when such a value is OR-ed into another register it solves
"value == 0" by inverting the recorded operations. From then on it uses the recovered byte as a concrete
value, so the accumulator stays concrete along the chain.
"""
import re
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "crackme17_register_vm.cpp"
NAMES = {0x10: "LDI", 0x11: "LDB", 0x20: "ADD", 0x21: "XOR", 0x22: "OR", 0x24: "MOV", 0x30: "CMP", 0x31: "JNE",
         0x40: "HALT_OK", 0x41: "HALT_FAIL"}
SIZE = {0x10: 6, 0x11: 3, 0x20: 3, 0x21: 3, 0x22: 3, 0x24: 3, 0x30: 3, 0x31: 3, 0x40: 1, 0x41: 1}
MASK = 0xFFFFFFFF


def program() -> list[int]:
    text = SRC.read_text(encoding="utf-8")
    body = re.search(r"kProgram\[\]\s*=\s*\{(.*?)\};", text, re.S).group(1)
    return [int(x, 16) for x in re.findall(r"0x[0-9A-Fa-f]{2}", body)]


def disassemble(code: list[int]) -> list[tuple[int, str, list[int]]]:
    out, pc = [], 0
    while pc < len(code):
        op = code[pc]
        args = code[pc + 1: pc + SIZE[op]]
        if op == 0x10:
            args = [args[0], args[1] | args[2] << 8 | args[3] << 16 | args[4] << 24]
        elif op == 0x31:
            args = [args[0] | args[1] << 8]
        out.append((pc, NAMES[op], args))
        pc += SIZE[op]
    return out


def key() -> str:
    regs: dict[int, object] = {r: 0 for r in range(4)}  # register -> int constant, or ("sym", index, [ops])
    solved: dict[int, int] = {}
    for _, name, a in disassemble(program()):
        if name == "LDI":
            regs[a[0]] = a[1]
        elif name == "LDB":
            regs[a[0]] = solved[a[1]] if a[1] in solved else ("sym", a[1], [])
        elif name in ("XOR", "ADD"):
            dst, src = regs[a[0]], regs[a[1]]
            if isinstance(src, tuple):
                raise ValueError("two unknown input bytes in one operation: not a pattern this solver inverts")
            if isinstance(dst, tuple):
                dst[2].append((name, src))
            else:
                regs[a[0]] = (dst ^ src) if name == "XOR" else (dst + src) & MASK
        elif name == "MOV":
            regs[a[0]] = regs[a[1]]
        elif name == "OR":
            dst, src = regs[a[0]], regs[a[1]]
            if isinstance(src, tuple):
                value = 0                               # err |= r: the key is right only if r == 0
                for op, c in reversed(src[2]):          # invert the recorded operations
                    value = (value ^ c) if op == "XOR" else (value - c) & MASK
                solved[src[1]] = value
                regs[a[1]] = 0
            elif isinstance(dst, tuple):
                raise ValueError("OR into an unknown value: not a pattern this solver inverts")
            else:
                regs[a[0]] = dst | src
        elif name == "CMP":
            if isinstance(regs[a[0]], tuple) or isinstance(regs[a[1]], tuple):
                raise ValueError("compare on an unknown value: not a pattern this solver inverts")
    return "".join(chr(solved[i]) for i in sorted(solved))


def answer() -> str:
    return key() + "\n"


WRONG = [
    # Last character off by one.
    key()[:-1] + chr(ord(key()[-1]) + 1) + "\n",
    # First character off by one: the accumulator makes every later check fail too.
    chr(ord(key()[0]) + 1) + key()[1:] + "\n",
    # Key reversed.
    key()[::-1] + "\n",
    # Lower case.
    key().lower() + "\n",
    # Seven characters: wrong length (exit 2).
    key()[:7] + "\n",
]
