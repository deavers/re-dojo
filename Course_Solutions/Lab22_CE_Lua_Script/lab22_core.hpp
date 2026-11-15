// ============================================================================
// [Lab 22] The Wandering Relic - relic that moves every round, round check and flag (no I/O)
// ============================================================================
// Shared by lab22_ce_lua_script.cpp (the game) and check/lab22_selftest.cpp (CTest).
// Every round the relic is placed at a new heap address with a new charge; the old one stays behind as a ghost
// (same header, alive = 0, charge drained to 0) and must not be touched. The vault keeps its pointer only XOR-ed with a key that
// changes every round, so there is no stable pointer path. The relic must hold a charge of exactly 100 at the end
// of 10 rounds in a row; a round lasts one second in the game. The series is counted from the relic's charge at
// the end of every round (g_Good, one byte per round), not from Vault::streak, which is only shown. g_Good is
// game memory too (a vector in the heap): writing it during a pause wins without a script, but costs more than the
// script (a known exception, guide section 6).
// In the game a round that lasts kSlowRoundMs or longer (the process was paused to edit by hand) does not count
// and starts the series over.
//   Relic (0x20 bytes): +0x00 char[4] "RLC!", +0x04 u8 alive, +0x05 u8 kind, +0x06 u16 round,
//                       +0x08 i32 charge, +0x0C i32 stability, +0x10 u64 owner, +0x18 u64 reserved
// The live relic starts with 52 4C 43 21 01 ("RLC!" + alive = 1), a ghost with 52 4C 43 21 00.
// ============================================================================
#pragma once

#include <cstddef>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <sstream>
#include <string>
#include <vector>

namespace lab22
{

struct Relic
{
    char magic[4];           // +0x00 "RLC!"
    std::uint8_t alive;      // +0x04
    std::uint8_t kind;       // +0x05
    std::uint16_t round;     // +0x06
    std::int32_t charge;     // +0x08
    std::int32_t stability;  // +0x0C
    std::uint64_t owner;     // +0x10
    std::uint64_t reserved;  // +0x18
};

static_assert(offsetof(Relic, alive) == 0x04 && offsetof(Relic, charge) == 0x08, "Relic layout");
static_assert(sizeof(Relic) == 0x20, "Relic size");

struct Vault
{
    std::uint64_t sealed;    // +0x00 relic address XOR key
    std::uint64_t key;       // +0x08 new every round
    std::uint32_t round;     // +0x10
    std::uint32_t streak;    // +0x14 rounds in a row with charge 100
};

constexpr std::int32_t kChargeGoal = 100;
constexpr std::uint32_t kStreakGoal = 10;
constexpr std::uint32_t kRoundsInGame = 30;
constexpr long long kSlowRoundMs = 3000; // the game only: a round this long breaks the series

struct Block
{
    unsigned char* begin;
    std::size_t size;
};

inline Vault g_Vault{};
inline std::vector<Relic*> g_Relics;   // every relic ever placed (the last one is alive)
inline std::vector<std::int32_t> g_GhostCharge; // charge each relic had when it became a ghost
inline std::vector<Block> g_Blocks;    // relics and junk: what a memory scan of the vault's heap sees
inline bool g_Tampered = false;
// One byte per round since the run started or since the last slow round: 1 if the relic ended the round with
// exactly kChargeGoal. The series is the run of 1s at the end.
inline std::vector<std::uint8_t> g_Good;

struct Rng
{
    std::uint32_t s;
    std::uint32_t Next()
    {
        s ^= s << 13;
        s ^= s >> 17;
        s ^= s << 5;
        return s;
    }
};
inline Rng g_Rng{1};

inline Relic* Live()
{
    return g_Relics.empty() ? nullptr : g_Relics.back();
}

inline std::uint32_t Series()
{
    std::uint32_t n = 0;
    for (auto it = g_Good.rbegin(); it != g_Good.rend() && *it == 1; ++it)
    {
        ++n;
    }
    return n;
}

// Ends the current round (check) and places the relic for the next one. 'slow': the round lasted kSlowRoundMs or
// longer (the game measures it; the CTest harness has no clock and never passes it).
inline void NextRound(bool slow = false)
{
    if (Relic* old = Live())
    {
        if (slow)
        {
            g_Good.clear();
        }
        else
        {
            g_Good.push_back(old->charge == kChargeGoal ? 1 : 0);
        }
        g_Vault.streak = Series(); // shown on screen, never read back
        old->alive = 0;
        old->charge = 0; // a ghost goes dark: any write to it shows
        g_GhostCharge.push_back(old->charge);
    }
    for (std::size_t i = 0; i + 1 < g_Relics.size(); ++i)
    {
        if (g_Relics[i]->charge != g_GhostCharge[i])
        {
            g_Tampered = true; // a ghost was written to
        }
    }
    const std::size_t junk = 32 + g_Rng.Next() % 480;
    unsigned char* j = new unsigned char[junk]();
    g_Blocks.push_back({j, junk});
    Relic* r = new Relic{};
    std::memcpy(r->magic, "RLC!", 4);
    r->alive = 1;
    r->kind = static_cast<std::uint8_t>(1 + g_Rng.Next() % 3);
    r->round = static_cast<std::uint16_t>(g_Vault.round + 1);
    r->charge = static_cast<std::int32_t>(1 + g_Rng.Next() % 60);
    r->stability = static_cast<std::int32_t>(g_Rng.Next() % 1000);
    r->owner = g_Rng.Next();
    g_Relics.push_back(r);
    g_Blocks.push_back({reinterpret_cast<unsigned char*>(r), sizeof(Relic)});
    g_Vault.round += 1;
    g_Vault.key = (static_cast<std::uint64_t>(g_Rng.Next()) << 32) | g_Rng.Next();
    g_Vault.sealed = reinterpret_cast<std::uintptr_t>(r) ^ g_Vault.key;
}

inline void Start(std::uint32_t seed)
{
    g_Rng = Rng{seed | 1u};
    g_Vault = Vault{};
    g_Tampered = false;
    g_Good.clear();
    NextRound();
}

inline bool Won()
{
    return Series() >= kStreakGoal && !g_Tampered;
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

// The flag mixes a neutral tag with the streak goal and the charge the relic held.
inline std::string MakeFlag()
{
    const std::string seal = "lab22|" + std::to_string(kStreakGoal) + "|" + std::to_string(kChargeGoal);
    std::ostringstream out;
    out << "FLAG{LAB22_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab22
