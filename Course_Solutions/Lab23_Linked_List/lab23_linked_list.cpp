// ============================================================================
// [Lab 23] The Long Caravan (Tier D- | Difficulty: 2.7/10)
// ============================================================================
// PURPOSE:
//   Builds on Lab 17 (nested structs). The wagons of the caravan are not in
//   an array: each one points to the next. Find the strongbox that really
//   travels with the caravan and fill it.
//
// QUEST OBJECTIVE:
//   The strongbox in the caravan carries exactly 7777 gold; every other
//   wagon, the spare and the order of the caravan stay as they were.
//
// Exit codes: 0 quest complete (flag printed), 1 counted and wrong, 3 quit / end of input.
// ============================================================================

#include <iostream>
#include <random>

#include "lab23_core.hpp"

using lab23::g_Caravan;

static void PrintState(bool apprentice)
{
    std::cout << "\n====================================================================\n";
    std::cout << "  [LAB 23 | TIER D-] THE LONG CARAVAN\n";
    std::cout << "====================================================================\n";
    if (apprentice)
    {
        std::cout << "   Caravan at 0x" << std::hex << std::uppercase << reinterpret_cast<std::uintptr_t>(&g_Caravan)
                  << std::dec << "\n";
    }
    std::cout << "   Day " << g_Caravan.day << ". Wagons:";
    for (const lab23::Wagon* p = g_Caravan.head; p != nullptr; p = p->next)
    {
        std::cout << " " << p->name;
    }
    std::cout << "\n   Total load: " << lab23::TotalWeight() << " kg\n";
    std::cout << "--------------------------------------------------------------------\n";
    std::cout << "  The guild pays when the strongbox carries exactly 7777 gold.\n";
}

int main()
{
    std::random_device rd;
    lab23::Build(static_cast<std::uint32_t>(rd()));

    std::cout << "Select Training Mode:\n";
    std::cout << "  [1] Apprentice Mode (Shows the caravan address)\n";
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
        std::cout << "  [1] Travel a day\n";
        std::cout << "  [9] Ask the guild to count the strongbox (once)\n";
        std::cout << "  [0] Quit\n> ";
        int choice = 0;
        if (!(std::cin >> choice) || choice == 0)
        {
            std::cout << "The caravan makes camp.\n";
            return 3;
        }
        g_Caravan.day += 1;
        if (choice != 9)
        {
            continue;
        }
        if (lab23::CheckWin())
        {
            std::cout << "\n********************************************************************\n";
            std::cout << "  [QUEST COMPLETE - TIER D- CLEARED!] The guild pays out.\n";
            std::cout << "  " << lab23::MakeFlag() << "\n";
            std::cout << "********************************************************************\n";
            return 0;
        }
        std::cout << ">> The guild counts and shakes its head.\n";
        return 1;
    }
}
