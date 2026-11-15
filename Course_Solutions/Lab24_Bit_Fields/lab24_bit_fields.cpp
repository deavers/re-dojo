// ============================================================================
// [Lab 24] The Oathbound (Tier D | Difficulty: 2.8/10)
// ============================================================================
// PURPOSE:
//   Builds on Lab 02 (bitmasks) and Lab 17 (struct layout). Several small
//   values share one integer, and the abilities are a set of flags. Change
//   exactly the bits the oath needs and nothing else.
//
// QUEST OBJECTIVES (the oath holds when ALL are true):
//   1. Level 99, class Paladin, blessed, not poisoned
//   2. Mood and quest progress exactly as they were
//   3. Abilities exactly Dash, Double Jump and Wall Climb - no curse
//
// Exit codes: 0 oath sworn (flag printed), 3 quit / end of input.
// ============================================================================

#include <iostream>
#include <random>

#include "lab24_core.hpp"

using lab24::g_Hero;

static void PrintState(bool apprentice)
{
    const std::uint32_t s = g_Hero.status;
    std::cout << "\n====================================================================\n";
    std::cout << "  [LAB 24 | TIER D] THE OATHBOUND\n";
    std::cout << "====================================================================\n";
    if (apprentice)
    {
        std::cout << "   Hero at 0x" << std::hex << std::uppercase << reinterpret_cast<std::uintptr_t>(&g_Hero)
                  << std::dec << "\n";
    }
    std::cout << "   Level " << lab24::Field(s, lab24::kLevelShift, lab24::kLevelMask) << " "
              << lab24::kClassNames[lab24::Field(s, lab24::kClassShift, lab24::kClassMask)] << ", mood "
              << lab24::kMoodNames[lab24::Field(s, lab24::kMoodShift, lab24::kMoodMask)]
              << (lab24::Field(s, lab24::kPoisonedBit, 1) ? ", poisoned" : "")
              << (lab24::Field(s, lab24::kBlessedBit, 1) ? ", blessed" : "") << "\n";
    std::cout << "   Quest progress: " << (s >> lab24::kQuestShift) << "\n";
    std::cout << "   Abilities:";
    const struct
    {
        std::uint16_t bit;
        const char* name;
    } names[] = {{lab24::kDash, "Dash"},   {lab24::kSwim, "Swim"},          {lab24::kDoubleJump, "Double Jump"},
                 {lab24::kGlide, "Glide"}, {lab24::kWallClimb, "Wall Climb"}, {lab24::kCursed, "Cursed"}};
    for (const auto& n : names)
    {
        if (g_Hero.abilities & n.bit)
        {
            std::cout << " " << n.name;
        }
    }
    std::cout << "\n--------------------------------------------------------------------\n";
    std::cout << "  The oath: level 99 Paladin, blessed, not poisoned; Dash, Double Jump, Wall Climb, no curse.\n";
}

int main()
{
    std::random_device rd;
    lab24::Build(static_cast<std::uint32_t>(rd()));

    std::cout << "Select Training Mode:\n";
    std::cout << "  [1] Apprentice Mode (Shows the hero address)\n";
    std::cout << "  [2] Hardcore Mode   (Hides addresses - pure Cheat Engine scan)\n> ";
    int mode = 1;
    if (!(std::cin >> mode))
    {
        return 3;
    }
    const bool apprentice = (mode != 2);

    while (true)
    {
        PrintState(apprentice);
        std::cout << "Actions:\n";
        std::cout << "  [1] Train        (+1 level)\n";
        std::cout << "  [2] Drink water  (mood changes)\n";
        std::cout << "  [3] Learn Swim\n";
        std::cout << "  [9] Swear the oath\n";
        std::cout << "  [0] Quit\n> ";
        int choice = 0;
        if (!(std::cin >> choice) || choice == 0)
        {
            std::cout << "The hero rests.\n";
            return 3;
        }
        std::uint32_t& s = g_Hero.status;
        if (choice == 1 && lab24::Field(s, lab24::kLevelShift, lab24::kLevelMask) < lab24::kLevelCapInGame)
        {
            s += 1u << lab24::kLevelShift;
        }
        else if (choice == 2)
        {
            const std::uint32_t mood = (lab24::Field(s, lab24::kMoodShift, lab24::kMoodMask) + 1) & lab24::kMoodMask;
            s = (s & ~(lab24::kMoodMask << lab24::kMoodShift)) | (mood << lab24::kMoodShift);
        }
        else if (choice == 3)
        {
            g_Hero.abilities = static_cast<std::uint16_t>(g_Hero.abilities | lab24::kSwim);
        }
        if (lab24::CheckWin(g_Hero))
        {
            std::cout << "\n********************************************************************\n";
            std::cout << "  [QUEST COMPLETE - TIER D CLEARED!] The oath is sworn.\n";
            std::cout << "  " << lab24::MakeFlag(g_Hero) << "\n";
            std::cout << "********************************************************************\n";
            return 0;
        }
        if (choice == 9)
        {
            std::cout << ">> The oath does not hold.\n";
        }
    }
}
