// [Lab 36] Archive checker: picks an install id, prints "CHALLENGE: <install id>", reads an archive as hex from
// stdin (whitespace between bytes allowed) and loads it the way the game does.
// Exit: 0 admitted (flag), 1 the archive does not load or the legend is not reached, 2 malformed input.
#include <array>
#include <cctype>
#include <iostream>
#include <iterator>
#include <random>
#include <string>
#include <vector>

#include "lab36_core.hpp"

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
    const std::uint32_t install = static_cast<std::uint32_t>(rd());
    std::cout << "CHALLENGE: " << install << std::endl;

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
        if (v < 0 || file.size() > lab36::kMaxArchive)
        {
            std::cout << "FAILED: the archive must be hex bytes\n";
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
        std::cout << "FAILED: the archive must be hex bytes\n";
        return 2;
    }
    std::array<std::string, lab36::kEntryCount> data;
    if (!lab36::Load(file, install, data))
    {
        std::cout << "FAILED: the archive does not load\n";
        return 1;
    }
    if (!lab36::CheckWin(data))
    {
        std::cout << "FAILED: the Hall stays closed\n";
        return 1;
    }
    std::cout << lab36::MakeFlag(install, data) << "\n";
    return 0;
}
