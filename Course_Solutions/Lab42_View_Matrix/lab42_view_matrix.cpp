// ============================================================================
// [Lab 42] The Shade in the Lens (Tier B- | Difficulty: 5.1/10)
// ============================================================================
// PURPOSE:
//   Builds on Lab 08 (3D math and WorldToScreen). This renderer keeps no
//   camera position and no angles: only the matrix it projects with. Find it
//   in memory, work out how it is laid out, and put the HUD marker exactly on
//   the Shade - the one creature the renderer does not draw.
//
// QUEST OBJECTIVE:
//   The HUD marker is shown and sits on the Shade (within half a pixel, at the
//   Shade's depth); the scene itself stays untouched.
//
// Exit codes: 0 marker on the Shade (flag printed), 1 checked and missed, 3 quit / end of input.
// ============================================================================

#include <iostream>
#include <random>

#include "lab42_core.hpp"

using lab42::g_Renderer;

static bool g_BlindMode = false;
static std::uint32_t g_Seed = 0;

static void PrintState()
{
    std::cout << "\n====================================================================\n";
    std::cout << "  [LAB 42 | TIER B-] THE SHADE IN THE LENS\n";
    std::cout << "====================================================================\n";
    if (!g_BlindMode)
    {
        std::cout << "   Renderer at 0x" << std::hex << std::uppercase << reinterpret_cast<std::uintptr_t>(&g_Renderer)
                  << std::dec << "\n";
    }
    std::cout << "   Frame " << g_Renderer.frame << ", screen " << g_Renderer.width << " x " << g_Renderer.height << "\n";
    for (std::size_t i = 0; i < lab42::kEntities; ++i)
    {
        const lab42::Entity& e = g_Renderer.entities[i];
        double x = 0.0, y = 0.0, depth = 0.0;
        if (lab42::MayDraw(g_Renderer, g_Seed, i) &&
            lab42::WorldToScreen(g_Renderer.viewProj, e.pos, g_Renderer.width, g_Renderer.height, x, y, depth))
        {
            std::cout << "   Lantern #" << e.id << " drawn at (" << static_cast<long>(x) << ", " << static_cast<long>(y)
                      << ")\n";
        }
    }
    std::cout << "   HUD marker: " << (g_Renderer.overlay.shown == 1 ? "shown" : "hidden") << "\n";
    std::cout << "--------------------------------------------------------------------\n";
    std::cout << "  Put the HUD marker on the Shade. The Shade is not drawn.\n";
}

int main()
{
    std::random_device rd;
    const std::uint32_t seed = static_cast<std::uint32_t>(rd());
    g_Seed = seed;
    lab42::Reset(g_Renderer, seed);

    std::cout << "Select Training Mode:\n";
    std::cout << "  [1] Apprentice Mode (Shows the renderer address)\n";
    std::cout << "  [2] Hardcore Mode   (Hides addresses - pure Cheat Engine scan)\n> ";
    int mode = 1;
    if (!(std::cin >> mode))
    {
        return 3;
    }
    g_BlindMode = (mode == 2);

    while (true)
    {
        PrintState();
        std::cout << "Actions:\n";
        std::cout << "  [1] Render a frame\n";
        std::cout << "  [9] Ask the seer: is the marker on the Shade?\n";
        std::cout << "  [0] Quit\n> ";
        int choice = 0;
        if (!(std::cin >> choice) || choice == 0)
        {
            std::cout << "The lens goes dark.\n";
            return 3;
        }
        g_Renderer.frame += 1;
        if (choice == 9)
        {
            if (lab42::CheckWin(g_Renderer, seed))
            {
                std::cout << "\n********************************************************************\n";
                std::cout << "  [QUEST COMPLETE - TIER B- CLEARED!] The Shade is marked.\n";
                std::cout << "  " << lab42::MakeFlag(g_Renderer, seed) << "\n";
                std::cout << "********************************************************************\n";
                return 0;
            }
            std::cout << ">> The seer sees nothing under the marker.\n";
            return 1;
        }
    }
}
