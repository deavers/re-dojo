// ============================================================================
// [Lab 49] The Herald's Wager (Tier A- | Difficulty: 6.0/10)
// ============================================================================
// PURPOSE:
//   Builds on Lab 09 (internal hooks). Every hit in the arena goes through
//   one function, ApplyDamage. Change what it does for the hero only: the
//   hero takes no damage, everyone else is hit exactly as before - and the
//   original code still does that work. Patch the code, not the numbers.
//
// QUEST OBJECTIVES (the herald pays out when ALL are true):
//   1. At least two rounds fought since the last rest
//   2. The hero untouched, every other fighter hit as usual
//   3. ApplyDamage still runs its own code for everyone else
//
// Exit codes: 0 wager won (flag printed), 2 no executable memory, 3 quit / end of input.
// ============================================================================

#include <cstring>
#include <iostream>

#include "lab49_core.hpp"

#if defined(_WIN32)
#include <windows.h>
#else
#include <sys/mman.h>
#endif

using lab49::g_Arena;

namespace
{

unsigned char g_Original[lab49::kFnSize];

unsigned char* AllocCodePage()
{
#if defined(_WIN32)
    return static_cast<unsigned char*>(
        VirtualAlloc(nullptr, lab49::kPageSize, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE));
#else
    void* p = mmap(nullptr, lab49::kPageSize, PROT_READ | PROT_WRITE | PROT_EXEC, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    return p == MAP_FAILED ? nullptr : static_cast<unsigned char*>(p);
#endif
}

int CallApplyDamage(unsigned char* page)
{
    using Fn = int (*)();
    Fn fn = nullptr;
    std::memcpy(&fn, &page, sizeof(fn));
    return fn();
}

void PrintState(const unsigned char* page, bool apprentice)
{
    std::cout << "\n====================================================================\n";
    std::cout << "  [LAB 49 | TIER A-] THE HERALD'S WAGER\n";
    std::cout << "====================================================================\n";
    if (apprentice)
    {
        std::cout << "   ApplyDamage at 0x" << std::hex << std::uppercase << reinterpret_cast<std::uintptr_t>(page)
                  << ", arena at 0x" << reinterpret_cast<std::uintptr_t>(&g_Arena) << std::dec << "\n";
    }
    for (const lab49::Entity& e : g_Arena.entities)
    {
        std::cout << "   " << e.name << ": HP " << e.hp << " / " << e.maxHp << "\n";
    }
    std::cout << "   Rounds since the last rest: " << g_Arena.rounds << "\n";
    std::cout << "--------------------------------------------------------------------\n";
    std::cout << "  The herald bets that the hero cannot walk out of two rounds untouched.\n";
}

} // namespace

int main()
{
    unsigned char* page = AllocCodePage();
    if (page == nullptr)
    {
        std::cout << "No executable memory for the arena.\n";
        return 2;
    }
    lab49::ResetArena(g_Arena);
    lab49::BuildPage(page, &g_Arena);
    std::memcpy(g_Original, page, lab49::kFnSize);

    std::cout << "Select Training Mode:\n";
    std::cout << "  [1] Apprentice Mode (Shows the ApplyDamage and arena addresses)\n";
    std::cout << "  [2] Hardcore Mode   (Hides addresses)\n> ";
    int mode = 1;
    if (!(std::cin >> mode))
    {
        return 3;
    }
    const bool apprentice = (mode != 2);

    while (true)
    {
        PrintState(page, apprentice);
        std::cout << "Actions:\n";
        std::cout << "  [1] Fight a round   (everyone takes a hit)\n";
        std::cout << "  [2] Rest            (everyone back to full HP)\n";
        std::cout << "  [9] Call the herald\n";
        std::cout << "  [0] Quit\n> ";
        int choice = 0;
        if (!(std::cin >> choice) || choice == 0)
        {
            std::cout << "The arena empties.\n";
            return 3;
        }
        if (choice == 1)
        {
            lab49::Round(g_Arena, [page](std::size_t) {
                CallApplyDamage(page);
                return true;
            });
        }
        else if (choice == 2)
        {
            lab49::Rest(g_Arena);
        }
        else if (choice == 9)
        {
            lab49::Detour d{};
            if (lab49::CheckWin(g_Arena, page, reinterpret_cast<std::uintptr_t>(page), g_Original, d) &&
                lab49::ProbeTrampoline(g_Arena, page, d, [page](std::size_t) {
                    CallApplyDamage(page);
                    return true;
                }) &&
                lab49::ProbeHero(g_Arena, [page](std::size_t) {
                    CallApplyDamage(page);
                    return true;
                }))
            {
                std::cout << "\n********************************************************************\n";
                std::cout << "  [QUEST COMPLETE - TIER A- CLEARED!] The herald pays out.\n";
                std::cout << "  " << lab49::MakeFlag(g_Arena, d) << "\n";
                std::cout << "********************************************************************\n";
                return 0;
            }
            std::cout << ">> The herald keeps his gold.\n";
        }
    }
}
