// ============================================================================
// [Lab 26] The Pilgrim's Ledger - save format, load check, win check and flag (no I/O)
// ============================================================================
// Shared by lab26_save_ledger.cpp (the game) and check/lab26_selftest.cpp (the save checker).
//
// Save file, version 3, little-endian, 0x38 bytes:
//   +0x00  char[4] magic "PLGR"
//   +0x04  u16     version (3)
//   +0x06  u16     header size (0x18)
//   +0x08  u32     session: a save only loads in the session that wrote it
//   +0x0C  u32     payload size (0x20)
//   +0x10  u32     CRC32 (reflected, polynomial 0xEDB88320, init and final XOR 0xFFFFFFFF) over the whole
//                  file with this field set to zero
//   +0x14  u32     reserved (0)
//   +0x18  payload, stored XOR-ed with a keystream derived from the session (see Keystream)
// Payload (plain):
//   +0x00 u32 gold, +0x04 u16 level, +0x06 u16 hp, +0x08 u32 flags, +0x0C u32 playtime, +0x10 char[16] name
// The game's own writer (Serialize) caps gold at kGoldCap and level at kLevelCap, so a hero edited in memory
// and saved by the game never reaches the legend: the file itself has to be edited.
// ============================================================================
#pragma once

#include <array>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <sstream>
#include <string>
#include <vector>

namespace lab26
{

struct Hero
{
    std::uint32_t gold;     // +0x00
    std::uint16_t level;    // +0x04
    std::uint16_t hp;       // +0x06
    std::uint32_t flags;    // +0x08
    std::uint32_t playtime; // +0x0C
    char name[16];          // +0x10
};

static_assert(sizeof(Hero) == 0x20, "payload size");
static_assert(offsetof(Hero, flags) == 0x08, "flags offset");

constexpr char kMagic[4] = {'P', 'L', 'G', 'R'};
constexpr std::uint16_t kVersion = 3;
constexpr std::uint16_t kHeaderSize = 0x18;
constexpr std::uint32_t kPayloadSize = 0x20;
constexpr std::size_t kFileSize = kHeaderSize + kPayloadSize;
constexpr std::size_t kCrcAt = 0x10;
static_assert(kFileSize == 0x38, "file size");

constexpr std::uint32_t kFlagKingsFavour = 0x01;
constexpr std::uint32_t kFlagCursed = 0x04;
constexpr std::uint32_t kFlagSkyKey = 0x08;

// In-game limits and the legend: none of the goals can be reached by playing.
constexpr std::uint32_t kGoldCap = 9999;
constexpr std::uint16_t kLevelCap = 20;
constexpr std::uint32_t kGoldGoal = 1000000;
constexpr std::uint16_t kLevelGoal = 50;
constexpr std::uint32_t kFlagsGoal = kFlagKingsFavour | kFlagSkyKey; // favour kept, Sky Key, no curse

struct Game
{
    std::uint32_t session;
    Hero hero;
};

inline Game NewGame(std::uint32_t session)
{
    Game g{};
    g.session = session;
    g.hero.gold = 120;
    g.hero.level = 3;
    g.hero.hp = 100;
    g.hero.flags = kFlagKingsFavour | kFlagCursed;
    g.hero.playtime = 0;
    const char name[] = "Pilgrim";
    std::memcpy(g.hero.name, name, sizeof(name));
    return g;
}

inline std::uint32_t Crc32(const unsigned char* p, std::size_t n)
{
    std::uint32_t c = 0xFFFFFFFFu;
    for (std::size_t i = 0; i < n; ++i)
    {
        c ^= p[i];
        for (int b = 0; b < 8; ++b)
        {
            c = (c >> 1) ^ (0xEDB88320u & (0u - (c & 1u)));
        }
    }
    return c ^ 0xFFFFFFFFu;
}

// Keystream for the payload: xorshift32 seeded from the session, one byte (bits 8..15) per step.
inline std::array<unsigned char, kPayloadSize> Keystream(std::uint32_t session)
{
    std::uint32_t s = session * 0x9E3779B1u + 0x7F4A7C15u;
    if (s == 0)
    {
        s = 1;
    }
    std::array<unsigned char, kPayloadSize> out{};
    for (std::size_t i = 0; i < kPayloadSize; ++i)
    {
        s ^= s << 13;
        s ^= s >> 17;
        s ^= s << 5;
        out[i] = static_cast<unsigned char>(s >> 8);
    }
    return out;
}

template <typename T>
inline void Put(std::vector<unsigned char>& f, std::size_t at, T v)
{
    std::memcpy(f.data() + at, &v, sizeof(T));
}

template <typename T>
inline T Get(const std::vector<unsigned char>& f, std::size_t at)
{
    T v{};
    std::memcpy(&v, f.data() + at, sizeof(T));
    return v;
}

inline std::vector<unsigned char> Serialize(const Game& g)
{
    std::vector<unsigned char> f(kFileSize, 0);
    std::memcpy(f.data(), kMagic, sizeof(kMagic));
    Put<std::uint16_t>(f, 0x04, kVersion);
    Put<std::uint16_t>(f, 0x06, kHeaderSize);
    Put<std::uint32_t>(f, 0x08, g.session);
    Put<std::uint32_t>(f, 0x0C, kPayloadSize);
    const auto ks = Keystream(g.session);
    // The game writes its own limits at most: a hero edited in memory still saves capped gold and level, so the
    // legend can only come from editing the file itself.
    Hero h = g.hero;
    h.gold = h.gold > kGoldCap ? kGoldCap : h.gold;
    h.level = h.level > kLevelCap ? kLevelCap : h.level;
    unsigned char plain[kPayloadSize];
    std::memcpy(plain, &h, kPayloadSize);
    for (std::size_t i = 0; i < kPayloadSize; ++i)
    {
        f[kHeaderSize + i] = static_cast<unsigned char>(plain[i] ^ ks[i]);
    }
    Put<std::uint32_t>(f, kCrcAt, Crc32(f.data(), f.size()));
    return f;
}

// Loads a save written in 'session'. Every failure is reported the same way (no hint which check failed).
inline bool Load(const std::vector<unsigned char>& f, std::uint32_t session, Hero& out)
{
    if (f.size() != kFileSize || std::memcmp(f.data(), kMagic, sizeof(kMagic)) != 0 ||
        Get<std::uint16_t>(f, 0x04) != kVersion || Get<std::uint16_t>(f, 0x06) != kHeaderSize ||
        Get<std::uint32_t>(f, 0x08) != session || Get<std::uint32_t>(f, 0x0C) != kPayloadSize ||
        Get<std::uint32_t>(f, 0x14) != 0)
    {
        return false;
    }
    std::vector<unsigned char> zeroed = f;
    Put<std::uint32_t>(zeroed, kCrcAt, 0);
    if (Crc32(zeroed.data(), zeroed.size()) != Get<std::uint32_t>(f, kCrcAt))
    {
        return false;
    }
    const auto ks = Keystream(session);
    unsigned char plain[kPayloadSize];
    for (std::size_t i = 0; i < kPayloadSize; ++i)
    {
        plain[i] = static_cast<unsigned char>(f[kHeaderSize + i] ^ ks[i]);
    }
    std::memcpy(&out, plain, kPayloadSize);
    return true;
}

inline bool CheckWin(const Hero& h)
{
    return h.gold == kGoldGoal && h.level == kLevelGoal && h.flags == kFlagsGoal;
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

// The flag mixes a neutral tag, the session and the values read from the loaded save.
inline std::string MakeFlag(std::uint32_t session, const Hero& h)
{
    const std::string seal = "lab26|" + std::to_string(session) + "|" + std::to_string(h.gold) + "|" +
                             std::to_string(h.level) + "|" + std::to_string(h.flags);
    std::ostringstream out;
    out << "FLAG{LAB26_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab26
