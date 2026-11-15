// ============================================================================
// [Lab 49] The Herald's Wager - target function, arena, detour check, win check and flag (no I/O)
// ============================================================================
// Shared by lab49_detour_hook.cpp (the game) and check/lab49_selftest.cpp (CTest).
// ApplyDamage is not compiled C++: it is a fixed x86-64 byte blob copied into an executable code page, so its
// bytes are the same with every compiler. It makes no calls and uses only rax, rcx, rdx (volatile in both the
// Windows x64 and the System V ABI) and reads its arguments from g_Arena, whose address is patched into the
// first instruction when the page is built. The rest of the 0x1000-byte page is free space filled with 0xCC.
//
//   +0x00  48 B8 <imm64>   mov rax, imm64          ; &g_Arena (combat at +0x00)
//   +0x0A  48 8B 08        mov rcx, [rax]          ; combat.target
//   +0x0D  8B 50 08        mov edx, [rax+0x08]     ; combat.damage
//   +0x10  FF 40 0C        inc dword [rax+0x0C]    ; combat.hits
//   +0x13  29 51 10        sub [rcx+0x10], edx     ; target->hp -= damage
//   +0x16  8B 41 10        mov eax, [rcx+0x10]     ; return target->hp
//   +0x19  C3              ret
// ============================================================================
#pragma once

#include <array>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <sstream>
#include <string>

namespace lab49
{

constexpr std::size_t kPageSize = 0x1000;
constexpr std::size_t kFnSize = 0x1A;
constexpr std::size_t kImmAt = 0x02;
constexpr unsigned char kFill = 0xCC;

constexpr std::array<unsigned char, kFnSize> kApplyDamage = {
    0x48, 0xB8, 0, 0, 0, 0, 0, 0, 0, 0, // +0x00 mov rax, imm64
    0x48, 0x8B, 0x08,                   // +0x0A mov rcx, [rax]
    0x8B, 0x50, 0x08,                   // +0x0D mov edx, [rax+0x08]
    0xFF, 0x40, 0x0C,                   // +0x10 inc dword [rax+0x0C]
    0x29, 0x51, 0x10,                   // +0x13 sub [rcx+0x10], edx
    0x8B, 0x41, 0x10,                   // +0x16 mov eax, [rcx+0x10]
    0xC3,                               // +0x19 ret
};

// Instruction boundaries inside ApplyDamage: stolen bytes must end on one of them, at most at +0x16 (the probe
// below needs the 4 bytes after the stolen ones).
constexpr std::array<std::size_t, 6> kBoundaries = {0x0A, 0x0D, 0x10, 0x13, 0x16, 0x19};
constexpr std::size_t kMaxStolen = 0x16;
// The probe the herald puts right after the stolen bytes: inc dword [rax+0x14] (Arena::pad); ret.
constexpr std::array<unsigned char, 4> kProbe = {0xFF, 0x40, 0x14, 0xC3};

constexpr std::uint32_t kKindHero = 1;
constexpr std::uint32_t kKindMob = 2;
constexpr std::size_t kEntities = 4;
constexpr std::array<std::int32_t, kEntities> kDamage = {7, 5, 6, 9};
constexpr std::int32_t kMaxHp = 100;

struct Entity
{
    std::uint32_t id;     // +0x00
    std::uint32_t kind;   // +0x04
    char name[8];         // +0x08
    std::int32_t hp;      // +0x10
    std::int32_t maxHp;   // +0x14
};

struct Combat
{
    Entity* target;       // +0x00
    std::int32_t damage;  // +0x08
    std::uint32_t hits;   // +0x0C
};

struct Arena
{
    Combat combat;                  // +0x00
    std::uint32_t rounds;           // +0x10  rounds since the last rest
    std::uint32_t pad;              // +0x14
    Entity entities[kEntities];     // +0x18  entities[0] is the hero
};

static_assert(sizeof(void*) == 8, "x86-64 only");
static_assert(offsetof(Entity, kind) == 0x04 && offsetof(Entity, hp) == 0x10, "Entity layout");
static_assert(offsetof(Combat, damage) == 0x08 && offsetof(Combat, hits) == 0x0C, "Combat layout");
static_assert(offsetof(Arena, entities) == 0x18 && sizeof(Entity) == 0x18, "Arena layout");

inline Arena g_Arena{};
// How much the hero's HP changed inside ApplyDamage calls since the last rest, counted by Round around every call.
// Any change counts, in either direction (an HP near INT_MIN that wraps upwards under the sub is still a hit).
// Writing the hero's HP back afterwards (a freeze, a poke) does not undo it: the hero has to be spared by the code.
inline std::int64_t g_HeroLoss = 0;

inline void Rest(Arena& a)
{
    for (Entity& e : a.entities)
    {
        e.hp = e.maxHp;
    }
    a.combat.hits = 0;
    a.rounds = 0;
    g_HeroLoss = 0;
}

inline void ResetArena(Arena& a)
{
    a = Arena{};
    const char* const names[kEntities] = {"Hero", "Rat", "Wolf", "Bear"};
    for (std::size_t i = 0; i < kEntities; ++i)
    {
        Entity& e = a.entities[i];
        e.id = 100 + static_cast<std::uint32_t>(i);
        e.kind = (i == 0) ? kKindHero : kKindMob;
        std::memcpy(e.name, names[i], std::strlen(names[i]));
        e.maxHp = kMaxHp;
    }
    Rest(a);
}

// Fills a code page: ApplyDamage at +0x00 with the arena address patched in, 0xCC everywhere else.
inline void BuildPage(unsigned char* page, const Arena* ctx)
{
    std::memset(page, kFill, kPageSize);
    std::memcpy(page, kApplyDamage.data(), kFnSize);
    const std::uint64_t addr = reinterpret_cast<std::uintptr_t>(ctx);
    std::memcpy(page + kImmAt, &addr, sizeof(addr));
}

// One round: the game calls ApplyDamage once for every entity. 'call' runs the code at the start of the page.
// Any change of the hero's HP during a call (down, or up by a wrap-around) is added to g_HeroLoss.
template <typename Call>
inline bool Round(Arena& a, Call&& call)
{
    for (std::size_t i = 0; i < kEntities; ++i)
    {
        a.combat.target = &a.entities[i];
        a.combat.damage = kDamage[i];
        const std::int32_t heroBefore = a.entities[0].hp;
        if (!call(i))
        {
            return false;
        }
        const std::int64_t change = static_cast<std::int64_t>(a.entities[0].hp) - heroBefore;
        g_HeroLoss += change < 0 ? -change : change;
    }
    a.rounds += 1;
    return true;
}

struct Detour
{
    std::size_t hook;    // page offset the patched prologue jumps to
    std::size_t tramp;   // page offset of the trampoline
    std::size_t stolen;  // bytes copied from the prologue
};

inline std::int32_t Rel32(const unsigned char* p)
{
    std::int32_t v = 0;
    std::memcpy(&v, p, sizeof(v));
    return v;
}

// A detour: the prologue is a jump (E9 rel32, or FF 25 00000000 + absolute address) into the free space; somewhere
// in the free space a trampoline holds the stolen whole instructions followed by E9 back to the first byte after
// them; the rest of the body is untouched. 'original' is the page-built ApplyDamage (arena address patched in).
inline bool FindDetour(const unsigned char* page, std::uintptr_t base, const unsigned char* original, Detour& d)
{
    std::size_t patchLen = 0;
    long long target = 0;
    if (page[0] == 0xE9)
    {
        patchLen = 5;
        target = 5LL + Rel32(page + 1);
    }
    else if (page[0] == 0xFF && page[1] == 0x25 && Rel32(page + 2) == 0)
    {
        patchLen = 14;
        std::uint64_t abs = 0;
        std::memcpy(&abs, page + 6, sizeof(abs));
        target = (abs >= base && abs - base < kPageSize) ? static_cast<long long>(abs - base) : -1;
    }
    else
    {
        return false;
    }
    if (target < static_cast<long long>(kFnSize) || target >= static_cast<long long>(kPageSize))
    {
        return false;
    }
    for (const std::size_t n : kBoundaries)
    {
        if (n < patchLen || n > kMaxStolen || std::memcmp(page + n, original + n, kFnSize - n) != 0)
        {
            continue;
        }
        for (std::size_t x = kFnSize; x + n + 5 <= kPageSize; ++x)
        {
            if (std::memcmp(page + x, original, n) == 0 && page[x + n] == 0xE9 &&
                static_cast<long long>(x + n + 5) + Rel32(page + x + n + 1) == static_cast<long long>(n))
            {
                d = {static_cast<std::size_t>(target), x, n};
                return true;
            }
        }
    }
    return false;
}

// The wager: at least two rounds since the last rest, every maximum HP as the game set it (kMaxHp), the hero
// untouched (no HP change inside any call), every other entity hit exactly as the game hits it, the hit counter of
// the original code consistent, and ApplyDamage detoured (not rewritten).
inline bool CheckWin(const Arena& a, const unsigned char* page, std::uintptr_t base, const unsigned char* original,
                     Detour& d)
{
    if (a.rounds < 2 || g_HeroLoss != 0)
    {
        return false;
    }
    for (const Entity& e : a.entities)
    {
        if (e.maxHp != kMaxHp)
        {
            return false;
        }
    }
    if (a.entities[0].hp != kMaxHp)
    {
        return false;
    }
    for (std::size_t i = 1; i < kEntities; ++i)
    {
        if (a.entities[i].hp != a.entities[i].maxHp - static_cast<std::int32_t>(a.rounds) * kDamage[i])
        {
            return false;
        }
    }
    const std::uint32_t mobHits = static_cast<std::uint32_t>(kEntities - 1) * a.rounds;
    const std::uint32_t allHits = static_cast<std::uint32_t>(kEntities) * a.rounds;
    if (a.combat.hits != mobHits && a.combat.hits != allHits)
    {
        return false;
    }
    return FindDetour(page, base, original, d);
}

// Proves that the trampoline really runs: the herald writes kProbe over the body right after the stolen bytes,
// lets ApplyDamage hit a mob once, and expects the probe to fire (the trampoline jumped back into the body; the
// first stolen instruction set rax = &g_Arena again). Code page and arena are restored afterwards. A hook that
// does the work itself and leaves an unused trampoline in the page never reaches the probe.
template <typename Call>
inline bool ProbeTrampoline(Arena& a, unsigned char* page, const Detour& d, Call&& call)
{
    const Arena saved = a;
    unsigned char body[kFnSize];
    std::memcpy(body, page, kFnSize);
    std::memcpy(page + d.stolen, kProbe.data(), kProbe.size());
    a.pad = 0;
    a.combat.target = &a.entities[1];
    a.combat.damage = 0;
    const bool ran = call(std::size_t{1});
    const bool reached = ran && a.pad != 0;
    std::memcpy(page, body, kFnSize);
    a = saved;
    return reached;
}

// At judgment the herald strikes the hero once more through ApplyDamage: the code in the page must spare the hero
// right now: the hero's HP must not change at all. Nothing stored can be reset to fake it (g_HeroLoss is a plain counter a value scan finds). The arena
// is restored afterwards.
template <typename Call>
inline bool ProbeHero(Arena& a, Call&& call)
{
    const Arena saved = a;
    a.combat.target = &a.entities[0];
    a.combat.damage = kDamage[0];
    const std::int32_t before = a.entities[0].hp;
    const bool ran = call(std::size_t{0});
    const bool spared = ran && a.entities[0].hp == before;
    a = saved;
    return spared;
}

inline std::uint64_t Fnv1a64(const std::string& text)
{
    std::uint64_t h = 0xCBF29CE484222325ULL;
    for (const unsigned char c : text)
    {
        h ^= c;
        h *= 0x100000001B3ULL;
    }
    return h;
}

// The flag mixes a neutral tag with the rounds, the hit counter and where the detour lives.
inline std::string MakeFlag(const Arena& a, const Detour& d)
{
    const std::string seal = "lab49|" + std::to_string(a.rounds) + "|" + std::to_string(a.combat.hits) + "|" +
                             std::to_string(d.hook) + "|" + std::to_string(d.tramp) + "|" + std::to_string(d.stolen);
    std::ostringstream out;
    out << "FLAG{LAB49_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab49
