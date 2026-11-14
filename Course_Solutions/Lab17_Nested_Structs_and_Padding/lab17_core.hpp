// ============================================================================
// [Lab 17] Nested Structs & Padding - game state, win check and flag (no I/O)
// ============================================================================
// Shared by lab17_nested_padding.cpp (the target) and check/lab17_selftest.cpp (CTest).
// Offsets below are relative to the start of g_Hero.
// ============================================================================
#pragma once

#include <cstddef>
#include <cstdint>
#include <iomanip>
#include <sstream>
#include <string>

namespace lab17
{

struct Stats
{
    std::uint8_t level;    // Stats +0x00
    std::int32_t strength; // Stats +0x04  (3 padding bytes before it)
    std::uint16_t agility; // Stats +0x08
    double crit;           // Stats +0x10  (6 padding bytes before it: a double is 8-aligned)
};

struct Armor
{
    std::uint8_t tier;        // Armor +0x00
    std::uint16_t durability; // Armor +0x02  (1 padding byte before it)
    std::uint32_t enchant;    // Armor +0x04
};

#pragma pack(push, 1)
struct PackedLoot
{
    std::uint8_t rarity;     // Loot +0x00
    std::uint32_t goldValue; // Loot +0x01  (packed: NO padding, the int is unaligned)
    std::uint16_t quantity;  // Loot +0x05
};
#pragma pack(pop)

// What the screen shows: rounded display values the game rebuilds from the real fields every turn.
// Writing here changes only the picture, never the hero.
struct Hud
{
    std::int32_t critPercent; // Hud +0x00  crit * 100, rounded
    std::int32_t condition;   // Hud +0x04  durability as a percentage of kDurabilityFull
    std::int32_t lootSilver;  // Hud +0x08  loot gold * 10, rounded down to thousands
};

struct Hero
{
    std::uint32_t id; // Hero +0x00
    Stats stats;      // Hero +0x08  (8-aligned because of the double inside)
    Armor armor;      // Hero +0x20
    PackedLoot loot;  // Hero +0x28
    Hud hud;          // Hero +0x30  display cache
};

static_assert(offsetof(Stats, crit) == 0x10, "Stats.crit offset");
static_assert(sizeof(Stats) == 0x18, "Stats size");
static_assert(offsetof(Armor, durability) == 0x02, "Armor.durability offset");
static_assert(sizeof(Armor) == 0x08, "Armor size");
static_assert(offsetof(PackedLoot, goldValue) == 0x01, "PackedLoot.goldValue offset");
static_assert(sizeof(PackedLoot) == 0x07, "PackedLoot size");
static_assert(offsetof(Hero, stats) == 0x08, "Hero.stats offset");
static_assert(offsetof(Hero, armor) == 0x20, "Hero.armor offset");
static_assert(offsetof(Hero, loot) == 0x28, "Hero.loot offset");
static_assert(offsetof(Hero, hud) == 0x30, "Hero.hud offset");
static_assert(sizeof(Hero) == 0x40, "Hero size");
// Absolute offsets inside g_Hero: crit +0x18, durability +0x22, loot gold +0x29.

// Legend requirements: crit exactly 1.0, armor durability exactly 9999, loot gold value exactly 1000000.
// No action in the game changes these fields; the target randomises them at start (the screen shows only
// the rounded display cache), so neither a scan for a number on screen nor one from this file finds them.
constexpr double kCritGoal = 1.0;
constexpr std::uint16_t kDurabilityGoal = 9999;
constexpr std::uint32_t kLootGoal = 1000000;
constexpr std::int32_t kDurabilityFull = 2000;

inline Hero g_Hero = {7, {3, 14, 9, 0.05}, {2, 640, 3}, {1, 120, 2}, {}};

// Rebuilds the display cache from the real fields (the target calls it before every frame).
inline void RefreshHud(Hero& h)
{
    const std::uint32_t lootGold = h.loot.goldValue;
    h.hud.critPercent = static_cast<std::int32_t>(h.stats.crit * 100.0 + 0.5);
    h.hud.condition = static_cast<std::int32_t>(h.armor.durability) * 100 / kDurabilityFull;
    h.hud.lootSilver = static_cast<std::int32_t>(lootGold / 100U * 1000U);
}

inline bool CheckWin(const Hero& h)
{
    const std::uint32_t lootGold = h.loot.goldValue; // read through the packed member, never by pointer
    return h.stats.crit == kCritGoal && h.armor.durability == kDurabilityGoal && lootGold == kLootGoal;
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

// The flag mixes a neutral tag with the values the solver wrote.
inline std::string MakeFlag(const Hero& h)
{
    const std::uint32_t lootGold = h.loot.goldValue;
    const std::string seal = "lab17|" + std::to_string(static_cast<long long>(h.stats.crit * 100.0)) + "|" +
                             std::to_string(h.armor.durability) + "|" + std::to_string(lootGold);
    std::ostringstream out;
    out << "FLAG{LAB17_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab17
