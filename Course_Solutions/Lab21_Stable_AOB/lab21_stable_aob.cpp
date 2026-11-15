// ============================================================================
// [Lab 21] Two Builds, One Signature (Tier D- | Difficulty: 2.4/10)
// ============================================================================
// PURPOSE:
//   Builds on Lab 05 (code injection). An injection found by address breaks
//   with the next patch. The code of two builds of this game sits in memory;
//   write one byte signature (with wildcards) that finds the instruction
//   writing the ammo in both builds - and nothing else.
//
// QUEST OBJECTIVE:
//   Submit a signature that matches exactly once in each build and points at
//   the ammo write in both.
//
// Exit codes: 0 signature accepted (flag printed), 1 rejected, 2 malformed signature, 3 quit / end of input.
// ============================================================================

#include <iostream>
#include <string>

#include "lab21_core.hpp"

int main()
{
    std::cout << "Select Training Mode:\n";
    std::cout << "  [1] Apprentice Mode (Shows where both builds sit in memory)\n";
    std::cout << "  [2] Hardcore Mode   (Hides addresses)\n> ";
    int mode = 1;
    if (!(std::cin >> mode))
    {
        return 3;
    }
    while (true)
    {
        std::cout << "\n====================================================================\n";
        std::cout << "  [LAB 21 | TIER D-] TWO BUILDS, ONE SIGNATURE\n";
        std::cout << "====================================================================\n";
        if (mode != 2)
        {
            std::cout << "   Build 1.0 code at 0x" << std::hex << std::uppercase
                      << reinterpret_cast<std::uintptr_t>(lab21::kBuild10) << " (" << std::dec << sizeof(lab21::kBuild10)
                      << " bytes), build 1.1 code at 0x" << std::hex << reinterpret_cast<std::uintptr_t>(lab21::kBuild11)
                      << " (" << std::dec << sizeof(lab21::kBuild11) << " bytes)\n";
        }
        std::cout << "--------------------------------------------------------------------\n";
        std::cout << "  Find the instruction that writes the ammo, in both builds, with one signature.\n";
        std::cout << "Actions:\n";
        std::cout << "  [5] Submit a signature\n";
        std::cout << "  [0] Quit\n> ";
        int choice = 0;
        if (!(std::cin >> choice) || choice == 0)
        {
            std::cout << "The patch notes stay unread.\n";
            return 3;
        }
        if (choice != 5)
        {
            continue;
        }
        std::cout << "Signature (hex bytes, ?? for any byte, optional +offset at the end): ";
        std::string line;
        std::cin >> std::ws;
        if (!std::getline(std::cin, line))
        {
            return 3;
        }
        lab21::Pattern p;
        if (!lab21::Parse(line, p))
        {
            std::cout << ">> [FAILED] That is not a signature.\n";
            return 2;
        }
        if (!lab21::Check(p))
        {
            std::cout << ">> [FAILED] The signature does not hold in both builds.\n";
            return 1;
        }
        std::cout << "\n********************************************************************\n";
        std::cout << "  [QUEST COMPLETE - TIER D- CLEARED!] The signature survives the patch.\n";
        std::cout << "  " << lab21::MakeFlag(p) << "\n";
        std::cout << "********************************************************************\n";
        return 0;
    }
}
