// [Lab 49] Test-only x86-64 subset emulator. The selftest never runs learner bytes natively: a wrong patch must
// fail, not crash or hang the test. Supported: REX, mov r/m <-> r, mov r, imm32 / imm64, mov r/m, imm32 (C7 /0),
// add / or / and / sub / xor / cmp (01 09 21 29 31 39 and the r, r/m forms, 81 / 83 with an immediate), test (85),
// inc / dec / jmp r/m (FF /0 /1 /4, incl. FF 25 rip-relative), push / pop r64, jmp rel8 / rel32, jcc rel8 / rel32
// (no parity), ret, nop. Anything else, any access outside the registered regions, and code fetched outside the
// code page is a fault; a step limit stops loops.
#pragma once

#include <cstddef>
#include <cstdint>
#include <cstring>
#include <functional>
#include <vector>

namespace x64emu
{

enum class Stop
{
    Returned,
    Fault,
    StepLimit
};

struct Region
{
    std::uintptr_t lo;
    std::size_t size;
    bool writable;
};

struct Cpu
{
    std::uint64_t r[16] = {};
    std::uintptr_t rip = 0;
    bool zf = false, sf = false, cf = false, of = false;
    std::vector<Region> regions;
    std::uintptr_t codeLo = 0;
    std::size_t codeSize = 0;
    std::function<void(std::uintptr_t from, std::uintptr_t to)> onJump;

    static constexpr std::uintptr_t kSentinel = 0x10;

    bool Can(std::uintptr_t a, std::size_t n, bool write) const
    {
        for (const Region& g : regions)
        {
            if (a >= g.lo && n <= g.size && a - g.lo <= g.size - n && (!write || g.writable))
            {
                return true;
            }
        }
        return false;
    }

    bool Read(std::uintptr_t a, void* out, std::size_t n) const
    {
        if (!Can(a, n, false))
        {
            return false;
        }
        std::memcpy(out, reinterpret_cast<const void*>(a), n);
        return true;
    }

    bool Write(std::uintptr_t a, const void* in, std::size_t n) const
    {
        if (!Can(a, n, true))
        {
            return false;
        }
        std::memcpy(reinterpret_cast<void*>(a), in, n);
        return true;
    }

    bool Fetch(void* out, std::size_t n)
    {
        if (rip < codeLo || n > codeSize || rip - codeLo > codeSize - n)
        {
            return false;
        }
        std::memcpy(out, reinterpret_cast<const void*>(rip), n);
        rip += n;
        return true;
    }

    template <typename T>
    bool FetchT(T& v)
    {
        return Fetch(&v, sizeof(T));
    }

    static std::uint64_t Mask(int size)
    {
        return size == 8 ? ~0ULL : 0xFFFFFFFFULL;
    }

    static bool Sign(std::uint64_t v, int size)
    {
        return ((v >> (size * 8 - 1)) & 1) != 0;
    }

    struct ModRM
    {
        bool isReg = false;
        int reg = 0;    // reg field with REX.R
        int digit = 0;  // reg field without REX.R (opcode extension)
        int rm = 0;     // register when isReg
        std::uintptr_t addr = 0;
    };

    // immAfter: immediate bytes that follow the ModRM operand (needed for rip-relative addressing).
    bool Decode(int rex, ModRM& m, int immAfter)
    {
        std::uint8_t b = 0;
        if (!FetchT(b))
        {
            return false;
        }
        const int mod = b >> 6;
        m.digit = (b >> 3) & 7;
        m.reg = m.digit | ((rex & 4) ? 8 : 0);
        int rm = b & 7;
        if (mod == 3)
        {
            m.isReg = true;
            m.rm = rm | ((rex & 1) ? 8 : 0);
            return true;
        }
        std::uint64_t base = 0;
        std::int64_t disp = 0;
        bool ripRel = false;
        if (rm == 4)
        {
            std::uint8_t sib = 0;
            if (!FetchT(sib))
            {
                return false;
            }
            const int scale = sib >> 6;
            const int index = ((sib >> 3) & 7) | ((rex & 2) ? 8 : 0);
            const int baseReg = (sib & 7) | ((rex & 1) ? 8 : 0);
            if ((sib & 7) == 5 && mod == 0)
            {
                std::int32_t d32 = 0;
                if (!FetchT(d32))
                {
                    return false;
                }
                disp = d32;
            }
            else
            {
                base = r[baseReg];
            }
            if (index != 4)
            {
                base += r[index] << scale;
            }
        }
        else if (rm == 5 && mod == 0)
        {
            std::int32_t d32 = 0;
            if (!FetchT(d32))
            {
                return false;
            }
            disp = d32;
            ripRel = true;
        }
        else
        {
            base = r[rm | ((rex & 1) ? 8 : 0)];
        }
        if (mod == 1)
        {
            std::int8_t d8 = 0;
            if (!FetchT(d8))
            {
                return false;
            }
            disp += d8;
        }
        else if (mod == 2)
        {
            std::int32_t d32 = 0;
            if (!FetchT(d32))
            {
                return false;
            }
            disp += d32;
        }
        if (ripRel)
        {
            base = rip + static_cast<std::uint64_t>(immAfter);
        }
        m.addr = static_cast<std::uintptr_t>(base + static_cast<std::uint64_t>(disp));
        return true;
    }

    bool GetRM(const ModRM& m, int size, std::uint64_t& v) const
    {
        if (m.isReg)
        {
            v = r[m.rm] & Mask(size);
            return true;
        }
        v = 0;
        return Read(m.addr, &v, static_cast<std::size_t>(size));
    }

    bool SetRM(const ModRM& m, int size, std::uint64_t v)
    {
        if (m.isReg)
        {
            r[m.rm] = v & Mask(size);
            return true;
        }
        return Write(m.addr, &v, static_cast<std::size_t>(size));
    }

    // op: 0 add, 1 or, 4 and, 5 sub, 6 xor, 7 cmp. Returns the masked result and sets the flags.
    std::uint64_t Alu(int op, std::uint64_t a, std::uint64_t b, int size)
    {
        const std::uint64_t mk = Mask(size);
        a &= mk;
        b &= mk;
        std::uint64_t res = 0;
        cf = of = false;
        if (op == 0)
        {
            res = (a + b) & mk;
            cf = res < a;
            of = Sign((a ^ res) & (b ^ res), size);
        }
        else if (op == 5 || op == 7)
        {
            res = (a - b) & mk;
            cf = a < b;
            of = Sign((a ^ b) & (a ^ res), size);
        }
        else if (op == 1)
        {
            res = a | b;
        }
        else if (op == 4)
        {
            res = a & b;
        }
        else
        {
            res = a ^ b;
        }
        zf = res == 0;
        sf = Sign(res, size);
        return res;
    }

    bool Cond(int cc, bool& out) const
    {
        switch (cc >> 1)
        {
        case 0: out = of; break;
        case 1: out = cf; break;
        case 2: out = zf; break;
        case 3: out = cf || zf; break;
        case 4: out = sf; break;
        case 6: out = sf != of; break;
        case 7: out = zf || (sf != of); break;
        default: return false; // parity is not supported
        }
        if (cc & 1)
        {
            out = !out;
        }
        return true;
    }

    void Jump(std::uintptr_t from, std::uintptr_t to)
    {
        if (onJump)
        {
            onJump(from, to);
        }
        rip = to;
    }

    // 0 continue, 1 returned to the sentinel, 2 fault.
    int Step()
    {
        const std::uintptr_t at = rip;
        std::uint8_t b = 0;
        if (!FetchT(b))
        {
            return 2;
        }
        int rex = 0;
        if (b >= 0x40 && b <= 0x4F)
        {
            rex = b;
            if (!FetchT(b))
            {
                return 2;
            }
        }
        const int size = (rex & 8) ? 8 : 4;
        const int rexB = (rex & 1) ? 8 : 0;
        ModRM m;
        std::uint64_t a = 0, v = 0;
        switch (b)
        {
        case 0x90:
            return rexB ? 2 : 0;
        case 0xC3:
        {
            std::uint64_t ret = 0;
            if (!Read(static_cast<std::uintptr_t>(r[4]), &ret, 8))
            {
                return 2;
            }
            r[4] += 8;
            if (ret == kSentinel)
            {
                return 1;
            }
            Jump(at, static_cast<std::uintptr_t>(ret));
            return 0;
        }
        case 0x89:
            return Decode(rex, m, 0) && SetRM(m, size, r[m.reg]) ? 0 : 2;
        case 0x8B:
            if (!Decode(rex, m, 0) || !GetRM(m, size, v))
            {
                return 2;
            }
            r[m.reg] = v & Mask(size);
            return 0;
        case 0x01: case 0x09: case 0x21: case 0x29: case 0x31: case 0x39:
        {
            const int op = b >> 3;
            if (!Decode(rex, m, 0) || !GetRM(m, size, a))
            {
                return 2;
            }
            const std::uint64_t res = Alu(op, a, r[m.reg], size);
            return (op == 7 || SetRM(m, size, res)) ? 0 : 2;
        }
        case 0x03: case 0x0B: case 0x23: case 0x2B: case 0x33: case 0x3B:
        {
            const int op = b >> 3;
            if (!Decode(rex, m, 0) || !GetRM(m, size, v))
            {
                return 2;
            }
            const std::uint64_t res = Alu(op, r[m.reg], v, size);
            if (op != 7)
            {
                r[m.reg] = res;
            }
            return 0;
        }
        case 0x85:
            if (!Decode(rex, m, 0) || !GetRM(m, size, a))
            {
                return 2;
            }
            Alu(4, a, r[m.reg], size);
            return 0;
        case 0x81:
        case 0x83:
        {
            const int immLen = (b == 0x83) ? 1 : 4;
            if (!Decode(rex, m, immLen) || !GetRM(m, size, a))
            {
                return 2;
            }
            std::int64_t imm = 0;
            if (b == 0x83)
            {
                std::int8_t i8 = 0;
                if (!FetchT(i8))
                {
                    return 2;
                }
                imm = i8;
            }
            else
            {
                std::int32_t i32 = 0;
                if (!FetchT(i32))
                {
                    return 2;
                }
                imm = i32;
            }
            const int op = m.digit;
            if (op == 2 || op == 3)
            {
                return 2; // adc / sbb are not supported
            }
            const std::uint64_t res = Alu(op, a, static_cast<std::uint64_t>(imm), size);
            return (op == 7 || SetRM(m, size, res)) ? 0 : 2;
        }
        case 0xC7:
        {
            if (!Decode(rex, m, 4) || m.digit != 0)
            {
                return 2;
            }
            std::int32_t i32 = 0;
            if (!FetchT(i32))
            {
                return 2;
            }
            return SetRM(m, size, static_cast<std::uint64_t>(static_cast<std::int64_t>(i32))) ? 0 : 2;
        }
        case 0xFF:
        {
            if (!Decode(rex, m, 0))
            {
                return 2;
            }
            if (m.digit == 4)
            {
                std::uint64_t to = 0;
                if (!GetRM(m, 8, to))
                {
                    return 2;
                }
                Jump(at, static_cast<std::uintptr_t>(to));
                return 0;
            }
            if (m.digit > 1 || !GetRM(m, size, a))
            {
                return 2;
            }
            const bool keepCf = cf;
            const std::uint64_t res = Alu(m.digit == 0 ? 0 : 5, a, 1, size);
            cf = keepCf;
            return SetRM(m, size, res) ? 0 : 2;
        }
        case 0xEB:
        {
            std::int8_t d = 0;
            if (!FetchT(d))
            {
                return 2;
            }
            Jump(at, rip + static_cast<std::uintptr_t>(static_cast<std::intptr_t>(d)));
            return 0;
        }
        case 0xE9:
        {
            std::int32_t d = 0;
            if (!FetchT(d))
            {
                return 2;
            }
            Jump(at, rip + static_cast<std::uintptr_t>(static_cast<std::intptr_t>(d)));
            return 0;
        }
        case 0x0F:
        {
            std::uint8_t b2 = 0;
            std::int32_t d = 0;
            bool take = false;
            if (!FetchT(b2) || b2 < 0x80 || b2 > 0x8F || !FetchT(d) || !Cond(b2 & 0x0F, take))
            {
                return 2;
            }
            if (take)
            {
                Jump(at, rip + static_cast<std::uintptr_t>(static_cast<std::intptr_t>(d)));
            }
            return 0;
        }
        default:
            break;
        }
        if (b >= 0x70 && b <= 0x7F)
        {
            std::int8_t d = 0;
            bool take = false;
            if (!FetchT(d) || !Cond(b & 0x0F, take))
            {
                return 2;
            }
            if (take)
            {
                Jump(at, rip + static_cast<std::uintptr_t>(static_cast<std::intptr_t>(d)));
            }
            return 0;
        }
        if (b >= 0x50 && b <= 0x57)
        {
            r[4] -= 8;
            return Write(static_cast<std::uintptr_t>(r[4]), &r[(b - 0x50) | rexB], 8) ? 0 : 2;
        }
        if (b >= 0x58 && b <= 0x5F)
        {
            if (!Read(static_cast<std::uintptr_t>(r[4]), &v, 8))
            {
                return 2;
            }
            r[4] += 8;
            r[(b - 0x58) | rexB] = v;
            return 0;
        }
        if (b >= 0xB8 && b <= 0xBF)
        {
            const int reg = (b - 0xB8) | rexB;
            if (rex & 8)
            {
                std::uint64_t i64 = 0;
                if (!FetchT(i64))
                {
                    return 2;
                }
                r[reg] = i64;
            }
            else
            {
                std::uint32_t i32 = 0;
                if (!FetchT(i32))
                {
                    return 2;
                }
                r[reg] = i32;
            }
            return 0;
        }
        return 2;
    }

    // Calls the code at 'entry' with a fresh stack whose return address is the sentinel.
    Stop Call(std::uintptr_t entry, std::uintptr_t stackTop, int maxSteps)
    {
        for (std::uint64_t& reg : r)
        {
            reg = 0;
        }
        r[4] = stackTop - 8;
        const std::uint64_t sentinel = kSentinel;
        if (!Write(static_cast<std::uintptr_t>(r[4]), &sentinel, 8))
        {
            return Stop::Fault;
        }
        rip = entry;
        for (int i = 0; i < maxSteps; ++i)
        {
            const int s = Step();
            if (s == 1)
            {
                return Stop::Returned;
            }
            if (s == 2)
            {
                return Stop::Fault;
            }
        }
        return Stop::StepLimit;
    }
};

} // namespace x64emu
