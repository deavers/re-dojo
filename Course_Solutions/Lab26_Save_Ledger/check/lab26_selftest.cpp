// [Lab 26] Save checker: picks a session, prints "CHALLENGE: <session>", reads a save file as hex from stdin
// (whitespace between bytes allowed) and loads it the way the game does.
// Exit: 0 legend (flag), 1 the save does not load or the legend is not reached, 2 malformed input.
#include <cctype>
#include <iostream>
#include <iterator>
#include <random>
#include <string>
#include <vector>

#include "lab26_core.hpp"

static int HexValue(char c)
{
    if (c >= '0' && c <= '9')
    {
        return c - '0';
    }
    const char l = static_cast<char>(std::tolower(static_cast<unsigned char>(c)));
    return (l >= 'a' && l <= 'f') ? l - 'a' + 10 : -1;
}

int main()
{
    std::random_device rd;
    const std::uint32_t session = static_cast<std::uint32_t>(rd());
    std::cout << "CHALLENGE: " << session << std::endl;

    const std::string text((std::istreambuf_iterator<char>(std::cin)), std::istreambuf_iterator<char>());
    std::vector<unsigned char> file;
    int high = -1;
    for (const char c : text)
    {
        if (std::isspace(static_cast<unsigned char>(c)))
        {
            continue;
        }
        const int v = HexValue(c);
        if (v < 0 || file.size() > 4096)
        {
            std::cout << "FAILED: the save must be hex bytes\n";
            return 2;
        }
        if (high < 0)
        {
            high = v;
        }
        else
        {
            file.push_back(static_cast<unsigned char>(high * 16 + v));
            high = -1;
        }
    }
    if (file.empty() || high >= 0)
    {
        std::cout << "FAILED: the save must be hex bytes\n";
        return 2;
    }
    lab26::Hero hero{};
    if (!lab26::Load(file, session, hero))
    {
        std::cout << "FAILED: the save does not load\n";
        return 1;
    }
    if (!lab26::CheckWin(hero))
    {
        std::cout << "FAILED: no legend yet\n";
        return 1;
    }
    std::cout << lab26::MakeFlag(session, hero) << "\n";
    return 0;
}
