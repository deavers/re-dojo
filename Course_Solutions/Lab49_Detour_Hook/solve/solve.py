"""[Lab 49] Reference solution (SPOILER). Commands for check/lab49_selftest (code edits; the same bytes go into the
code page of the real game with Cheat Engine's memory viewer).

ApplyDamage starts with a 10-byte instruction (mov rax, imm64 = the arena address), so a 5-byte jmp steals exactly
that one instruction. Free space of the page holds:
  +0x100 hook: the stolen mov rax (copied), mov rcx, [rax]; cmp dword [rcx+0x04], 1 (hero kind); jne -> trampoline;
         mov eax, [rcx+0x10]; ret            (the hero: no damage, the original never runs)
  +0x200 trampoline: the stolen 10 bytes, then jmp to ApplyDamage+0x0A
Then the prologue becomes jmp +0x100 (E9 rel32) and five NOPs. The copies come first: patching the prologue
destroys the bytes that have to be stolen.
"""
import struct

HOOK, TRAMP, STOLEN = 0x100, 0x200, 0x0A


def jmp(src: int, dst: int) -> str:
    return "E9 " + " ".join(f"{b:02X}" for b in struct.pack("<i", dst - (src + 5)))


HOOK_BODY = "48 8B 08 83 79 04 01 75 04 8B 41 10 C3"  # 13 bytes after the stolen mov, jne skips mov eax + ret


def detour(hook_body: str = HOOK_BODY, back: int = STOLEN, stolen: int = STOLEN, tramp: int = TRAMP) -> str:
    to_tramp_at = HOOK + STOLEN + len(hook_body.split())
    return (f"ccopy 0x000 {hex(tramp)} {stolen}\n"
            f"cpoke {hex(tramp + stolen)} {jmp(tramp + stolen, back)}\n"
            f"ccopy 0x000 {hex(HOOK)} {STOLEN}\n"
            f"cpoke {hex(HOOK + STOLEN)} {hook_body} {jmp(to_tramp_at, tramp)}\n"
            f"cpoke 0x000 {jmp(0, HOOK)} 90 90 90 90 90\n")


def answer() -> str:
    return detour()


PATCH = f"cpoke 0x000 {jmp(0, HOOK)} 90 90 90 90 90\n"

WRONG = [
    # Rewrite in place: NOP the sub - nobody takes damage.
    "cpoke 0x013 90 90 90\n",
    # Full replacement, no trampoline: the hook does the damage itself (correct numbers, no original code).
    f"ccopy 0x000 {hex(HOOK)} {STOLEN}\n"
    f"cpoke {hex(HOOK + STOLEN)} 48 8B 08 8B 50 08 83 79 04 01 74 06 FF 40 0C 29 51 10 8B 41 10 C3\n" + PATCH,
    # The same replacement plus a valid trampoline that is never used: the shape is right, the trampoline never runs.
    f"ccopy 0x000 {hex(TRAMP)} {STOLEN}\ncpoke {hex(TRAMP + STOLEN)} {jmp(TRAMP + STOLEN, STOLEN)}\n"
    f"ccopy 0x000 {hex(HOOK)} {STOLEN}\n"
    f"cpoke {hex(HOOK + STOLEN)} 48 8B 08 8B 50 08 83 79 04 01 74 06 FF 40 0C 29 51 10 8B 41 10 C3\n" + PATCH,
    # The jmp back splits an instruction: only 5 bytes stolen, back to ApplyDamage+0x05.
    detour(stolen=5, back=5),
    # The trampoline jumps back to the prologue (the patched jmp): endless recursion.
    detour(back=0),
    # Garbage in the hook (0F 0B is ud2).
    "cpoke 0x100 0F 0B\n" + PATCH,
    # A hook that loops forever.
    "cpoke 0x100 EB FE\n" + PATCH,
    # The prologue patched, the free space left as int3.
    PATCH,
    # A hook that skips everyone: nobody takes damage.
    "cpoke 0x100 31 C0 C3\n" + PATCH,
    # The hook compares the id (+0x00) with the hero kind: the hero is never recognised.
    detour(hook_body="48 8B 08 83 39 01 75 04 8B 41 10 C3"),
    # Numbers instead of code: the hero's HP set once (it still drops every round).
    "poke 0x28 i32 1000\n",
    # A correct-looking detour with no hero logic (everyone goes through the trampoline) and the hero's HP written
    # back to 100 after the rounds / after every round (a freeze): the hero still lost HP inside the calls.
    detour(hook_body="") + "round\nround\nround\npoke 0x28 i32 100\n",
    detour(hook_body="") + "round\npoke 0x28 i32 100\nround\npoke 0x28 i32 100\nround\npoke 0x28 i32 100\n",
    # ... and the game's hero-loss counter zeroed too (a value scan finds it: 7 per round): the herald's last
    # strike at judgment still hurts the hero.
    detour(hook_body="") + "round\nround\npoke 0x28 i32 100\nlossreset\n",
    # The same with rounds and a poke but no detour at all.
    "round\nround\npoke 0x28 i32 100\n",
    # The hero's HP and maximum HP both set to 0x80000003 before every round (a freeze): the sub wraps the HP
    # upwards, so it never "drops"; the hit counter set as the reference hook leaves it. Any change counts, and the
    # maximum HP has to stay as the game set it.
    detour(hook_body="") + "poke 0x2C i32 -2147483645\n"
    + "poke 0x28 i32 -2147483645\nround\n" * 3 + "poke 0x28 i32 -2147483645\npoke 0x0C u32 9\n",
    "poke 0x2C i32 -2147483645\n" + "poke 0x28 i32 -2147483645\nround\n" * 3 + "poke 0x28 i32 -2147483645\n",
    # The reference detour with the maximum HP of the hero raised (the hero's HP matches it).
    detour() + "poke 0x2C i32 150\npoke 0x28 i32 150\nround\nround\n",
    # Out of the page and malformed bytes (exit 2).
    "cpoke 0x1000 90\n",
    "cpoke 0x100 XYZ\n",
    "ccopy 0x000 0xFFC 10\n",
]
