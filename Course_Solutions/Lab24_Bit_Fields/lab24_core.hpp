// ============================================================================
// [Lab 24] The Oathbound - packed status bits and ability flags, win check and flag (no I/O)
// ============================================================================
// Shared by lab24_bit_fields.cpp (the target) and check/lab24_selftest.cpp (CTest).
// status is one u32 packed like a C bitfield, low bits first (written with explicit shifts and masks, so the
// layout is the same with every compiler):
//   bits 0..2   mood       (3 bits)
//   bits 3..9   level      (7 bits)
//   bits 10..12 class      (3 bits)
//   bit  13     poisoned
//   bit  14     blessed
//   bit  15     reserved   (always 0)
//   bits 16..31 quest progress (16 bits, different on every start)
// abilities is a u16 set of flags (see the k... constants).
// ============================================================================
#pragma once

#include <cstddef>
#include <cstdint>
#include <iomanip>
#include <sstream>
#include <string>

namespace lab24
{

struct Hero
{
    std::uint32_t id;         // +0x00
    std::uint32_t status;     // +0x04  packed bits, see above
    std::uint16_t abilities;  // +0x08  flags
    std::uint16_t pad;        // +0x0A
    std::int32_t hp;          // +0x0C
};

static_assert(offsetof(Hero, status) == 0x04 && offsetof(Hero, abilities) == 0x08, "Hero layout");
static_assert(sizeof(Hero) == 0x10, "Hero size");

constexpr std::uint32_t kMoodShift = 0, kMoodMask = 0x7;
constexpr std::uint32_t kLevelShift = 3, kLevelMask = 0x7F;
constexpr std::uint32_t kClassShift = 10, kClassMask = 0x7;
constexpr std::uint32_t kPoisonedBit = 13, kBlessedBit = 14, kReservedBit = 15;
constexpr std::uint32_t kQuestShift = 16;

constexpr std::uint16_t kDash = 0x0001;
constexpr std::uint16_t kSwim = 0x0002;
constexpr std::uint16_t kDoubleJump = 0x0004;
constexpr std::uint16_t kGlide = 0x0010;
constexpr std::uint16_t kWallClimb = 0x0020;
constexpr std::uint16_t kCursed = 0x8000;

constexpr const char* kClassNames[8] = {"Peasant", "Warrior", "Rogue", "Mage", "Ranger", "Paladin", "Bard", "Monk"};
constexpr const char* kMoodNames[8] = {"grim", "tired", "calm", "eager", "proud", "steady", "wild", "lost"};

// The oath: level 99, Paladin, blessed, not poisoned, mood and quest progress untouched;
// abilities exactly Dash + Double Jump + Wall Climb (no curse).
constexpr std::uint32_t kLevelGoal = 99;
constexpr std::uint32_t kClassGoal = 5;
constexpr std::uint16_t kAbilitiesGoal = kDash | kDoubleJump | kWallClimb;
constexpr std::uint32_t kLevelCapInGame = 30;

constexpr std::uint32_t Field(std::uint32_t s, std::uint32_t shift, std::uint32_t mask)
{
    return (s >> shift) & mask;
}

inline Hero g_Hero{};
inline std::uint32_t g_StartMood = 0;   // kept outside the hero, for the win check
inline std::uint32_t g_StartQuest = 0;

inline void Build(std::uint32_t seed)
{
    std::uint32_t s = seed | 1u;
    s ^= s << 13;
    s ^= s >> 17;
    s ^= s << 5;
    const std::uint32_t quest = 0x0100u + (s % 0xFE00u); // 16 bits, never 0
    g_StartMood = 5;
    g_StartQuest = quest;
    g_Hero = Hero{};
    g_Hero.id = 24;
    g_Hero.status = (g_StartMood << kMoodShift) | (12u << kLevelShift) | (2u << kClassShift) | (1u << kPoisonedBit) |
                    (quest << kQuestShift);
    g_Hero.abilities = static_cast<std::uint16_t>(kDash | kCursed);
    g_Hero.hp = 100;
}

inline bool CheckWin(const Hero& h)
{
    const std::uint32_t s = h.status;
    return Field(s, kLevelShift, kLevelMask) == kLevelGoal && Field(s, kClassShift, kClassMask) == kClassGoal &&
           Field(s, kBlessedBit, 1) == 1 && Field(s, kPoisonedBit, 1) == 0 && Field(s, kReservedBit, 1) == 0 &&
           Field(s, kMoodShift, kMoodMask) == g_StartMood && (s >> kQuestShift) == g_StartQuest &&
           h.abilities == kAbilitiesGoal;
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

// The flag mixes a neutral tag with the decoded fields.
inline std::string MakeFlag(const Hero& h)
{
    const std::uint32_t s = h.status;
    const std::string seal = "lab24|" + std::to_string(Field(s, kLevelShift, kLevelMask)) + "|" +
                             std::to_string(Field(s, kClassShift, kClassMask)) + "|" +
                             std::to_string(Field(s, kBlessedBit, 1)) + "|" + std::to_string(Field(s, kPoisonedBit, 1)) +
                             "|" + std::to_string(h.abilities);
    std::ostringstream out;
    out << "FLAG{LAB24_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab24
