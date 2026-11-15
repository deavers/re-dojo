// ============================================================================
// [Lab 35] The Nameless Census (Tier C | Difficulty: 4.2/10)
// ============================================================================
// PURPOSE:
//   Builds on Lab 16 (arrays of structs) and Crackme 03 (reading a hash loop).
//   The census keeps no names, only a number computed from each name. Work out
//   how this game turns a name into that number, find the Warden and win them
//   over.
//
// QUEST OBJECTIVE:
//   The Warden becomes an ally; nobody else in the census changes.
//
// Exit codes: 0 quest complete (flag printed), 1 judged and wrong, 3 quit / end of input.
// ============================================================================

#include <iostream>
#include <random>

#include "lab35_core.hpp"

using lab35::g_World;

static void PrintState(bool apprentice)
{
    std::cout << "\n====================================================================\n";
    std::cout << "  [LAB 35 | TIER C] THE NAMELESS CENSUS\n";
    std::cout << "====================================================================\n";
    if (apprentice)
    {
        std::cout << "   World at 0x" << std::hex << std::uppercase << reinterpret_cast<std::uintptr_t>(&g_World)
                  << std::dec << "\n";
    }
    std::cout << "   Day " << g_World.day << ". Souls in the census: " << g_World.count << "\n";
    std::cout << "--------------------------------------------------------------------\n";
    std::cout << "  The council listens once the Warden stands with you.\n";
}

int main()
{
    std::random_device rd;
    const std::uint32_t seed = static_cast<std::uint32_t>(rd());
    lab35::Build(seed);

    std::cout << "Select Training Mode:\n";
    std::cout << "  [1] Apprentice Mode (Shows the world address)\n";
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
        std::cout << "  [1] Wait a day\n";
        std::cout << "  [9] Bring your case before the council (once)\n";
        std::cout << "  [0] Quit\n> ";
        int choice = 0;
        if (!(std::cin >> choice) || choice == 0)
        {
            std::cout << "The census closes its books.\n";
            return 3;
        }
        g_World.day += 1;
        if (choice != 9)
        {
            continue;
        }
        if (lab35::CheckWin())
        {
            std::cout << "\n********************************************************************\n";
            std::cout << "  [QUEST COMPLETE - TIER C CLEARED!] The council listens.\n";
            std::cout << "  " << lab35::MakeFlag(seed) << "\n";
            std::cout << "********************************************************************\n";
            return 0;
        }
        std::cout << ">> The council turns away.\n";
        return 1;
    }
}
