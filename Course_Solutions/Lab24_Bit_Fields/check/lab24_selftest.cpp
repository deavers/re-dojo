// [Lab 24] CTest harness: builds the hero with random quest bits, applies Cheat Engine-like edits from stdin, then
// checks the oath. Exit: 0 oath sworn (flag), 1 not yet, 2 malformed command / out-of-bounds address.
#include <iostream>
#include <random>

#include "dojo_selftest.hpp"
#include "lab24_core.hpp"

int main()
{
    std::random_device rd;
    lab24::Build(static_cast<std::uint32_t>(rd()));
    dojo::Harness h;
    h.object = reinterpret_cast<unsigned char*>(&lab24::g_Hero);
    h.objectSize = sizeof(lab24::g_Hero);
    const int rc = dojo::Run(h);
    if (rc != 0)
    {
        std::cout << "FAILED: harness rc=" << rc << "\n";
        return rc;
    }
    if (!lab24::CheckWin(lab24::g_Hero))
    {
        std::cout << "FAILED: the oath does not hold\n";
        return 1;
    }
    std::cout << lab24::MakeFlag(lab24::g_Hero) << "\n";
    return 0;
}
