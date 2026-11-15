// [Lab 23] CTest harness: builds a caravan with a random heap layout, applies Cheat Engine-like edits from stdin
// (chain from the caravan object), then checks the quest.
// Exit: 0 quest complete (flag), 1 not yet, 2 malformed command / out-of-bounds address.
#include <iostream>
#include <random>

#include "dojo_selftest.hpp"
#include "lab23_core.hpp"

int main()
{
    std::random_device rd;
    lab23::Build(static_cast<std::uint32_t>(rd()));

    dojo::Harness h;
    h.object = reinterpret_cast<unsigned char*>(&lab23::g_Caravan);
    h.objectSize = sizeof(lab23::g_Caravan);
    for (lab23::Wagon* w : lab23::g_Start.order)
    {
        h.regions.push_back({reinterpret_cast<const unsigned char*>(w), sizeof(lab23::Wagon)});
    }
    h.regions.push_back({reinterpret_cast<const unsigned char*>(lab23::g_Caravan.pool),
                         sizeof(lab23::Wagon*) * lab23::kSpares});
    for (lab23::Wagon* w : lab23::g_Start.spares)
    {
        h.regions.push_back({reinterpret_cast<const unsigned char*>(w), sizeof(lab23::Wagon)});
    }
    const int rc = dojo::Run(h);
    if (rc != 0)
    {
        std::cout << "FAILED: harness rc=" << rc << "\n";
        return rc;
    }
    if (!lab23::CheckWin())
    {
        std::cout << "FAILED: the guild shakes its head\n";
        return 1;
    }
    std::cout << lab23::MakeFlag() << "\n";
    return 0;
}
