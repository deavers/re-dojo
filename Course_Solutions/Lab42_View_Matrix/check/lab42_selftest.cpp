// [Lab 42] CTest harness: builds the scene of a random seed, prints "CHALLENGE: <seed>", applies Cheat Engine-like
// edits to g_Renderer from stdin, then checks the marker once.
// Exit: 0 marker on the Shade (flag), 1 missed or the scene was changed, 2 malformed command / out-of-bounds address.
#include <iostream>
#include <random>

#include "dojo_selftest.hpp"
#include "lab42_core.hpp"

int main()
{
    std::random_device rd;
    const std::uint32_t seed = static_cast<std::uint32_t>(rd());
    lab42::Reset(lab42::g_Renderer, seed);
    std::cout << "CHALLENGE: " << seed << std::endl;

    dojo::Harness h;
    h.object = reinterpret_cast<unsigned char*>(&lab42::g_Renderer);
    h.objectSize = sizeof(lab42::g_Renderer);
    const int rc = dojo::Run(h);
    if (rc != 0)
    {
        std::cout << "FAILED: harness rc=" << rc << "\n";
        return rc;
    }
    if (!lab42::CheckWin(lab42::g_Renderer, seed))
    {
        std::cout << "FAILED: the marker is not on the Shade\n";
        return 1;
    }
    std::cout << lab42::MakeFlag(lab42::g_Renderer, seed) << "\n";
    return 0;
}
