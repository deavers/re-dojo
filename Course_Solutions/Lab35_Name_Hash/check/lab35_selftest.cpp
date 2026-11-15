// [Lab 35] CTest harness: builds the census of a random seed, prints "CHALLENGE: <seed>", applies Cheat Engine-like
// edits from stdin (poke on g_World, chain through the souls pointer), then judges once.
// Exit: 0 quest complete (flag), 1 not yet, 2 malformed command / out-of-bounds address.
#include <iostream>
#include <random>

#include "dojo_selftest.hpp"
#include "lab35_core.hpp"

int main()
{
    std::random_device rd;
    const std::uint32_t seed = static_cast<std::uint32_t>(rd());
    lab35::Build(seed);
    std::cout << "CHALLENGE: " << seed << std::endl;

    dojo::Harness h;
    h.object = reinterpret_cast<unsigned char*>(&lab35::g_World);
    h.objectSize = sizeof(lab35::g_World);
    h.regions.push_back({reinterpret_cast<const unsigned char*>(lab35::g_World.souls),
                         sizeof(lab35::Soul) * lab35::kSouls});
    const int rc = dojo::Run(h);
    if (rc != 0)
    {
        std::cout << "FAILED: harness rc=" << rc << "\n";
        return rc;
    }
    if (!lab35::CheckWin())
    {
        std::cout << "FAILED: the council turns away\n";
        return 1;
    }
    std::cout << lab35::MakeFlag(seed) << "\n";
    return 0;
}
