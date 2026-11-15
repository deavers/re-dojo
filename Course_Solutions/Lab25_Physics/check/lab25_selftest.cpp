// [Lab 25] CTest harness: applies Cheat Engine-like edits and game actions from stdin (act jump / act run /
// act restart), then checks the landing. Exit: 0 landed (flag), 1 not landed or moved by hand, 2 malformed.
#include <iostream>
#include <random>
#include <string>

#include "dojo_selftest.hpp"
#include "lab25_core.hpp"

int main()
{
    std::random_device rd;
    lab25::Reset(lab25::g_Runner, static_cast<std::uint32_t>(rd()));
    dojo::Harness h;
    h.object = reinterpret_cast<unsigned char*>(&lab25::g_Runner);
    h.objectSize = sizeof(lab25::g_Runner);
    h.act = [](const std::string& name)
    {
        if (name == "jump")
        {
            lab25::Jump(lab25::g_Runner);
        }
        else if (name == "run")
        {
            for (int i = 0; i < lab25::kTicksPerSecond; ++i)
            {
                lab25::Tick(lab25::g_Runner);
            }
        }
        else if (name == "restart")
        {
            const float g = lab25::g_Runner.gravity, j = lab25::g_Runner.jumpSpeed;
            lab25::Reset(lab25::g_Runner, 1u);
            lab25::g_Runner.gravity = g;
            lab25::g_Runner.jumpSpeed = j;
        }
        else
        {
            return false;
        }
        return true;
    };
    const int rc = dojo::Run(h);
    if (rc != 0)
    {
        std::cout << "FAILED: harness rc=" << rc << "\n";
        return rc;
    }
    if (!lab25::CheckWin())
    {
        std::cout << "FAILED: not on the ledge" << (lab25::g_Truth.teleported ? " (moved by hand)" : "") << "\n";
        return 1;
    }
    std::cout << lab25::MakeFlag() << "\n";
    return 0;
}
