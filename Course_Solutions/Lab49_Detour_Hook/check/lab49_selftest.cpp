// [Lab 49] CTest harness. Builds the code page in a plain buffer (never executed natively), applies code edits from
// stdin, fights rounds with ApplyDamage run in a small x86-64 emulator, then checks the wager.
// Commands:  ccopy <src> <dst> <len>          copy bytes inside the code page (the stolen instructions)
//            cpoke <off> <hex byte> ...       write bytes into the code page
//            poke <off> <type> <value>        write into g_Arena (types as in dojo_selftest.hpp)
//            round                            fight one round now (edits may follow it); without any "round"
//                                             command three rounds are fought after all edits
//            lossreset                        write 0 over the game's hero-loss counter (models a memory edit)
// Exit: 0 wager won (flag), 1 not won / the patched code faulted or looped, 2 malformed command or out of bounds.
#include <cctype>
#include <functional>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

#include "dojo_selftest.hpp"
#include "lab49_core.hpp"
#include "lab49_x64emu.hpp"

namespace
{

alignas(16) unsigned char g_Page[lab49::kPageSize];
unsigned char g_Original[lab49::kFnSize];
alignas(16) unsigned char g_Stack[0x1000];

bool InPage(std::size_t off, std::size_t len)
{
    return len <= lab49::kPageSize && off <= lab49::kPageSize - len;
}

int ApplyCommands(const std::function<int()>& fight, int& rounds)
{
    std::string line;
    while (std::getline(std::cin, line))
    {
        if (!line.empty() && line.back() == '\r')
        {
            line.pop_back();
        }
        if (line.empty() || line[0] == '#')
        {
            continue;
        }
        std::istringstream in(line);
        std::string cmd, a, b, c;
        in >> cmd;
        std::size_t x = 0, y = 0, n = 0;
        if (cmd == "ccopy")
        {
            if (!(in >> a >> b >> c) || !dojo::ParseOffset(a, x) || !dojo::ParseOffset(b, y) ||
                !dojo::ParseOffset(c, n) || n == 0 || !InPage(x, n) || !InPage(y, n))
            {
                return 2;
            }
            std::memmove(g_Page + y, g_Page + x, n);
        }
        else if (cmd == "cpoke")
        {
            std::vector<unsigned char> bytes;
            std::string tok;
            if (!(in >> a) || !dojo::ParseOffset(a, x))
            {
                return 2;
            }
            while (in >> tok)
            {
                if (tok.size() != 2 || !std::isxdigit(static_cast<unsigned char>(tok[0])) ||
                    !std::isxdigit(static_cast<unsigned char>(tok[1])))
                {
                    return 2;
                }
                bytes.push_back(static_cast<unsigned char>(std::stoul(tok, nullptr, 16)));
            }
            if (bytes.empty() || !InPage(x, bytes.size()))
            {
                return 2;
            }
            std::memcpy(g_Page + x, bytes.data(), bytes.size());
        }
        else if (cmd == "lossreset")
        {
            lab49::g_HeroLoss = 0;
        }
        else if (cmd == "round")
        {
            const int rc = fight();
            if (rc != 0)
            {
                return rc;
            }
            rounds += 1;
        }
        else if (cmd == "poke")
        {
            std::vector<unsigned char> bytes;
            if (!(in >> a >> b) || !dojo::ParseOffset(a, x) || !dojo::Encode(b, dojo::RestOfLine(in), bytes) ||
                bytes.size() > sizeof(lab49::Arena) || x > sizeof(lab49::Arena) - bytes.size())
            {
                return 2;
            }
            std::memcpy(reinterpret_cast<unsigned char*>(&lab49::g_Arena) + x, bytes.data(), bytes.size());
        }
        else
        {
            return 2;
        }
    }
    return 0;
}

} // namespace

int main()
{
    lab49::ResetArena(lab49::g_Arena);
    lab49::BuildPage(g_Page, &lab49::g_Arena);
    std::memcpy(g_Original, g_Page, lab49::kFnSize);
    const auto page = reinterpret_cast<std::uintptr_t>(g_Page);
    x64emu::Cpu cpu;
    cpu.codeLo = page;
    cpu.codeSize = lab49::kPageSize;
    cpu.regions = {{page, lab49::kPageSize, false},
                   {reinterpret_cast<std::uintptr_t>(&lab49::g_Arena), sizeof(lab49::Arena), true},
                   {reinterpret_cast<std::uintptr_t>(g_Stack), sizeof(g_Stack), true}};
    bool enteredBody = false;
    cpu.onJump = [&](std::uintptr_t from, std::uintptr_t to)
    {
        const bool fromOutside = from < page || from >= page + lab49::kFnSize;
        if (fromOutside && to > page && to < page + lab49::kFnSize)
        {
            enteredBody = true; // a jump back into ApplyDamage past its first byte: the trampoline's way home
        }
    };
    bool originalSkipped = false;
    // One round in the emulator: 0 fought, 1 the patched code faulted or never returned.
    const auto fight = [&]() -> int
    {
        bool crashed = false;
        lab49::Round(lab49::g_Arena, [&](std::size_t who) {
            enteredBody = false;
            const x64emu::Stop s = cpu.Call(page, reinterpret_cast<std::uintptr_t>(g_Stack) + sizeof(g_Stack), 2000);
            if (s != x64emu::Stop::Returned)
            {
                crashed = true;
                return false;
            }
            if (who != 0 && !enteredBody)
            {
                originalSkipped = true;
            }
            return true;
        });
        if (crashed)
        {
            std::cout << "FAILED: the patched code faulted or never returned\n";
            return 1;
        }
        return 0;
    };
    int rounds = 0;
    const int rc = ApplyCommands(fight, rounds);
    if (rc != 0)
    {
        std::cout << (rc == 2 ? "FAILED: bad command\n" : "");
        return rc;
    }
    for (int round = 0; rounds == 0 && round < 3; ++round)
    {
        if (fight() != 0)
        {
            return 1;
        }
    }
    if (originalSkipped)
    {
        std::cout << "FAILED: the original code did not run for every other fighter\n";
        return 1;
    }
    lab49::Detour d{};
    if (!lab49::CheckWin(lab49::g_Arena, g_Page, page, g_Original, d))
    {
        std::cout << "FAILED: the herald keeps his gold\n";
        return 1;
    }
    const bool probed = lab49::ProbeTrampoline(lab49::g_Arena, g_Page, d, [&](std::size_t) {
        return cpu.Call(page, reinterpret_cast<std::uintptr_t>(g_Stack) + sizeof(g_Stack), 2000) ==
               x64emu::Stop::Returned;
    });
    const bool spared = probed && lab49::ProbeHero(lab49::g_Arena, [&](std::size_t) {
        return cpu.Call(page, reinterpret_cast<std::uintptr_t>(g_Stack) + sizeof(g_Stack), 2000) ==
               x64emu::Stop::Returned;
    });
    if (probed && !spared)
    {
        std::cout << "FAILED: the herald's last strike hurt the hero";
        std::cout << std::endl;
        return 1;
    }
    if (!probed)
    {
        std::cout << "FAILED: the trampoline never ran\n";
        return 1;
    }
    std::cout << lab49::MakeFlag(lab49::g_Arena, d) << "\n";
    return 0;
}
