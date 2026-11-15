// ============================================================================
// [Lab 22] The Wandering Relic (Tier D- | Difficulty: 2.5/10)
// ============================================================================
// PURPOSE:
//   Builds on Lab 21 (byte signatures). The relic moves to a new address
//   every round, and a round lasts one second. No pointer leads to it and
//   no frozen address keeps up: write a Cheat Engine Lua script that finds
//   the relic every round and charges it.
//
// QUEST OBJECTIVE:
//   The relic holds a charge of exactly 100 at the end of 10 rounds in a row;
//   the ghosts it leaves behind stay untouched.
//
// Exit codes: 0 vault opened (flag printed), 1 the run ended without it, 3 quit / end of input.
// ============================================================================

#include <chrono>
#include <iostream>
#include <random>
#include <thread>

#include "lab22_core.hpp"

int main()
{
    std::cout << "Select Training Mode:\n";
    std::cout << "  [1] Apprentice Mode (Shows the vault address and the relic address each round)\n";
    std::cout << "  [2] Hardcore Mode   (Hides addresses)\n> ";
    int mode = 1;
    if (!(std::cin >> mode))
    {
        return 3;
    }
    std::cout << "\n====================================================================\n";
    std::cout << "  [LAB 22 | TIER D-] THE WANDERING RELIC\n";
    std::cout << "====================================================================\n";
    if (mode != 2)
    {
        std::cout << "   Vault at 0x" << std::hex << std::uppercase << reinterpret_cast<std::uintptr_t>(&lab22::g_Vault)
                  << std::dec << "\n";
    }
    std::cout << "  The vault opens for a relic charged to exactly 100 at the end of 10 rounds in a row.\n";
    std::cout << "  Rounds last one second. Attach Cheat Engine, then:\n";
    std::cout << "  [1] Start the run\n";
    std::cout << "  [0] Quit\n> ";
    int choice = 0;
    if (!(std::cin >> choice) || choice != 1)
    {
        std::cout << "The vault stays shut.\n";
        return 3;
    }
    std::random_device rd;
    lab22::Start(static_cast<std::uint32_t>(rd()));
    auto roundStart = std::chrono::steady_clock::now();
    for (std::uint32_t i = 0; i < lab22::kRoundsInGame; ++i)
    {
        std::cout << "   Round " << lab22::g_Vault.round << ": relic placed";
        if (mode != 2)
        {
            std::cout << " at 0x" << std::hex << std::uppercase << reinterpret_cast<std::uintptr_t>(lab22::Live())
                      << std::dec;
        }
        std::cout << ", charge " << lab22::Live()->charge << std::endl;
        std::this_thread::sleep_for(std::chrono::seconds(1));
        // A round that dragged on (the process was paused) does not count: the series starts over.
        const bool slow = std::chrono::steady_clock::now() - roundStart >=
                          std::chrono::milliseconds(lab22::kSlowRoundMs);
        lab22::NextRound(slow);
        roundStart = std::chrono::steady_clock::now();
        std::cout << "   ... streak " << lab22::g_Vault.streak << (slow ? " (the round dragged on: start over)" : "")
                  << (lab22::g_Tampered ? " (a ghost was touched)" : "") << std::endl;
        if (lab22::Won())
        {
            std::cout << "\n********************************************************************\n";
            std::cout << "  [QUEST COMPLETE - TIER D- CLEARED!] The vault opens.\n";
            std::cout << "  " << lab22::MakeFlag() << "\n";
            std::cout << "********************************************************************\n";
            return 0;
        }
    }
    std::cout << ">> The vault closes. Run it again.\n";
    return 1;
}
