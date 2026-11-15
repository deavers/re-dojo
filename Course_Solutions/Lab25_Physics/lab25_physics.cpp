// ============================================================================
// [Lab 25] The Sky Ledge (Tier D | Difficulty: 2.9/10)
// ============================================================================
// PURPOSE:
//   Builds on Lab 12 (doubles and fuzzy scans) and Lab 16 (arrays of
//   structs). The runner's motion is a handful of floats that change every
//   tick. Find them, change the physics - not the position - and land on the
//   ledge that no ordinary jump can reach.
//
// QUEST OBJECTIVE:
//   Land on top of the pillar (height 12, between x = 40 and x = 44) by
//   falling onto it, without moving the runner by hand.
//
// Exit codes: 0 landed (flag printed), 3 quit / end of input.
// ============================================================================

#include <iostream>
#include <random>

#include "lab25_core.hpp"

using lab25::g_Runner;

static void PrintState(bool apprentice)
{
    std::cout << "\n====================================================================\n";
    std::cout << "  [LAB 25 | TIER D] THE SKY LEDGE\n";
    std::cout << "====================================================================\n";
    if (apprentice)
    {
        std::cout << "   Runner at 0x" << std::hex << std::uppercase << reinterpret_cast<std::uintptr_t>(&g_Runner)
                  << std::dec << "\n";
    }
    std::cout << "   Speed " << g_Runner.hudSpeedKmh << " km/h, height " << g_Runner.hudHeightM << " m, "
              << (g_Runner.grounded ? "on the ground" : "in the air") << "\n";
    std::cout << "   Track: pillar top at 12 m between 40 m and 44 m, the track ends at 60 m\n";
    std::cout << "--------------------------------------------------------------------\n";
    std::cout << "  Land on the pillar.\n";
}

int main()
{
    std::random_device rd;
    lab25::Reset(g_Runner, static_cast<std::uint32_t>(rd()));

    std::cout << "Select Training Mode:\n";
    std::cout << "  [1] Apprentice Mode (Shows the runner address)\n";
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
        std::cout << "  [1] Run for a second\n";
        std::cout << "  [2] Jump\n";
        std::cout << "  [3] Back to the start\n";
        std::cout << "  [0] Quit\n> ";
        int choice = 0;
        if (!(std::cin >> choice) || choice == 0)
        {
            std::cout << "The runner sits down.\n";
            return 3;
        }
        if (choice == 1)
        {
            for (int i = 0; i < lab25::kTicksPerSecond; ++i)
            {
                lab25::Tick(g_Runner);
            }
        }
        else if (choice == 2)
        {
            lab25::Jump(g_Runner);
        }
        else if (choice == 3)
        {
            const float g = g_Runner.gravity, j = g_Runner.jumpSpeed;
            lab25::Reset(g_Runner, 1u);
            g_Runner.gravity = g; // physics edits survive a restart, the position does not
            g_Runner.jumpSpeed = j;
        }
        if (lab25::CheckWin())
        {
            std::cout << "\n********************************************************************\n";
            std::cout << "  [QUEST COMPLETE - TIER D CLEARED!] The runner stands on the sky ledge.\n";
            std::cout << "  " << lab25::MakeFlag() << "\n";
            std::cout << "********************************************************************\n";
            return 0;
        }
        if (lab25::g_Run.finished)
        {
            std::cout << ">> The run is over"
                      << (g_Runner.landedOn == 2
                              ? " (the ledge does not count: the runner was moved by hand or jumped in the air)"
                              : "")
                      << ". [3] starts again.\n";
        }
    }
}
