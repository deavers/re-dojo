// ============================================================================
// [Lab 35] The Nameless Census - souls known only by the hash of their name (no I/O)
// ============================================================================
// Shared by lab35_name_census.cpp (the game) and check/lab35_selftest.cpp (CTest).
// The census keeps no names in memory: every soul carries only NameHash(name, salt). NameHash is FNV-1a 32 over
// the lowercase name with the FNV prime 0x01000193 and the start value kNameBasis (0x6E5A3C2B) XOR the salt of
// this run, not the standard 0x811C9DC5. The salt comes from the seed and is kept in the world (+0x10), so every
// hash changes from run to run: no hash is a constant of the program. Two decoys carry the standard FNV-1a 32
// (basis 0x811C9DC5 XOR the same salt, case kept) of "warden" and of "Warden".
//   World (static g_World): +0x00 u32 count, +0x04 u32 day, +0x08 Soul* souls (heap array of kSouls),
//                           +0x10 u32 salt, +0x14 u32 reserved
//   Soul (0x30 bytes): +0x00 u32 nameHash, +0x04 u8 allegiance (0 hostile, 1 neutral, 2 ally), +0x05 u8 kind,
//                      +0x06 u16 level, +0x08 i32 hp, +0x0C i32 maxHp, +0x10 f32 x, +0x14 f32 y,
//                      +0x18 u64 owner, +0x20 u32 flags, +0x24 u32 reserved, +0x28 u64 pad
// Win: the soul whose hash is NameHash("Warden", salt) is an ally (exactly 2); every other byte of every soul and
// the world itself are as built. The order of souls, the salt and the heap address change with the seed. The
// Warden and the decoys start hostile or neutral, like most souls.
// ============================================================================
#pragma once

#include <cstddef>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <sstream>
#include <string>
#include <vector>

namespace lab35
{

struct Soul
{
    std::uint32_t nameHash;  // +0x00
    std::uint8_t allegiance; // +0x04
    std::uint8_t kind;       // +0x05
    std::uint16_t level;     // +0x06
    std::int32_t hp;         // +0x08
    std::int32_t maxHp;      // +0x0C
    float x;                 // +0x10
    float y;                 // +0x14
    std::uint64_t owner;     // +0x18
    std::uint32_t flags;     // +0x20
    std::uint32_t reserved;  // +0x24
    std::uint64_t pad;       // +0x28
};

static_assert(offsetof(Soul, allegiance) == 0x04 && offsetof(Soul, hp) == 0x08, "Soul layout");
static_assert(sizeof(Soul) == 0x30, "Soul size");

struct World
{
    std::uint32_t count;    // +0x00
    std::uint32_t day;      // +0x04
    Soul* souls;            // +0x08
    std::uint32_t salt;     // +0x10  start value of every name hash is kNameBasis ^ salt
    std::uint32_t reserved; // +0x14
};

static_assert(offsetof(World, souls) == 0x08 && offsetof(World, salt) == 0x10, "World layout");

constexpr std::uint32_t kSouls = 96;
constexpr std::uint32_t kNameBasis = 0x6E5A3C2Bu;
constexpr std::uint32_t kFnvBasis = 0x811C9DC5u;
constexpr std::uint32_t kFnvPrime = 0x01000193u;
constexpr std::uint8_t kAlly = 2;

inline World g_World{};
inline std::uint32_t g_Seed = 0;
inline Soul* g_BuiltSouls = nullptr;
inline unsigned char* g_Junk = nullptr;
// The name the council looks for. Read through a volatile pointer, so the string stays in the program and the hash
// loop runs on it at judging time with every compiler.
inline const char* volatile g_WardenName = "Warden";

inline std::uint32_t NameHash(const char* name, std::uint32_t salt)
{
    std::uint32_t h = kNameBasis ^ salt;
    for (const char* p = name; *p != '\0'; ++p)
    {
        char c = *p;
        if (c >= 'A' && c <= 'Z')
        {
            c = static_cast<char>(c - 'A' + 'a');
        }
        h ^= static_cast<unsigned char>(c);
        h *= kFnvPrime;
    }
    return h;
}

// The standard FNV-1a 32 (case kept) with the same salt: what a stock FNV calculator would give.
inline std::uint32_t StockFnv(const char* name, std::uint32_t salt)
{
    std::uint32_t h = kFnvBasis ^ salt;
    for (const char* p = name; *p != '\0'; ++p)
    {
        h ^= static_cast<unsigned char>(*p);
        h *= kFnvPrime;
    }
    return h;
}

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

struct Picks
{
    std::uint32_t warden;
    std::uint32_t decoyLower;
    std::uint32_t decoyUpper;
};

// The salt of a run: drawn from the seed by a stream of its own (the census draws stay as they are).
inline std::uint32_t Salt(std::uint32_t seed)
{
    Rng rng{(seed ^ 0x5A17C0DEu) | 1u};
    rng.Next();
    return rng.Next();
}

// The first draws of the seed decide where the Warden and the two decoys stand.
inline Picks Pick(Rng& rng)
{
    Picks p{};
    p.warden = rng.Next() % kSouls;
    do
    {
        p.decoyLower = rng.Next() % kSouls;
    } while (p.decoyLower == p.warden);
    do
    {
        p.decoyUpper = rng.Next() % kSouls;
    } while (p.decoyUpper == p.warden || p.decoyUpper == p.decoyLower);
    return p;
}

// Fills out[kSouls] with the census of this seed and salt; returns the size of the junk block placed before it.
inline std::size_t Generate(std::uint32_t seed, std::uint32_t salt, Soul* out)
{
    Rng rng{seed | 1u};
    const Picks p = Pick(rng);
    const std::size_t junk = 64 + rng.Next() % 4096;
    const std::uint32_t warden = NameHash(g_WardenName, salt);
    const std::uint32_t lower = StockFnv("warden", salt);
    const std::uint32_t upper = StockFnv("Warden", salt);
    for (std::uint32_t i = 0; i < kSouls; ++i)
    {
        Soul& s = out[i];
        s = Soul{};
        do
        {
            s.nameHash = rng.Next();
        } while (s.nameHash == warden || s.nameHash == lower || s.nameHash == upper);
        s.allegiance = static_cast<std::uint8_t>(rng.Next() % 3);
        s.kind = static_cast<std::uint8_t>(1 + rng.Next() % 6);
        s.level = static_cast<std::uint16_t>(1 + rng.Next() % 60);
        s.maxHp = static_cast<std::int32_t>(50 + rng.Next() % 900);
        s.hp = static_cast<std::int32_t>(1 + rng.Next() % static_cast<std::uint32_t>(s.maxHp));
        s.x = static_cast<float>(rng.Next() % 2000) * 0.5f;
        s.y = static_cast<float>(rng.Next() % 2000) * 0.5f;
        s.owner = rng.Next();
        s.flags = rng.Next() & 0x00FF00FFu;
    }
    out[p.warden].nameHash = warden;
    out[p.decoyLower].nameHash = lower;
    out[p.decoyUpper].nameHash = upper;
    out[p.warden].allegiance = static_cast<std::uint8_t>(rng.Next() % 2);
    out[p.decoyLower].allegiance = static_cast<std::uint8_t>(rng.Next() % 2);
    out[p.decoyUpper].allegiance = static_cast<std::uint8_t>(rng.Next() % 2);
    return junk;
}

inline void Build(std::uint32_t seed)
{
    Rng rng{seed | 1u};
    Pick(rng);
    delete[] g_Junk;
    g_Junk = new unsigned char[64 + rng.Next() % 4096](); // the census lands at a new heap address every run
    delete[] g_BuiltSouls;
    g_BuiltSouls = new Soul[kSouls]();
    const std::uint32_t salt = Salt(seed);
    Generate(seed, salt, g_BuiltSouls);
    g_Seed = seed;
    g_World = World{kSouls, 1, g_BuiltSouls, salt, 0};
}

// The census as built is not kept as a copy in memory: it is generated again from the seed at judging time.
inline bool CheckWin()
{
    const std::uint32_t salt = g_World.salt;
    if (g_World.count != kSouls || g_World.souls != g_BuiltSouls || salt != Salt(g_Seed) || g_World.reserved != 0)
    {
        return false;
    }
    std::vector<Soul> built(kSouls);
    Generate(g_Seed, salt, built.data());
    const std::uint32_t warden = NameHash(g_WardenName, salt);
    bool found = false;
    for (std::uint32_t i = 0; i < kSouls; ++i)
    {
        Soul want = built[i];
        if (want.nameHash == warden)
        {
            want.allegiance = kAlly;
            found = true;
        }
        if (std::memcmp(&want, &g_World.souls[i], sizeof(Soul)) != 0)
        {
            return false;
        }
    }
    return found;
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

// The flag mixes a neutral tag with the seed of the run and the allegiance the Warden ended with.
inline std::string MakeFlag(std::uint32_t seed)
{
    const std::string seal = "lab35|" + std::to_string(seed) + "|" + std::to_string(kAlly);
    std::ostringstream out;
    out << "FLAG{LAB35_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab35
