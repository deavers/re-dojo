// [Lab 36] Archive checker: picks an install id, prints "CHALLENGE: <install id>", reads an archive as hex from
// stdin (whitespace between bytes allowed) and loads it the way the game does.
// The installer of this run is taken to have written the shipped settings. A line "installed <hex>" before the
// archive adds a settings text (hex of its bytes) that the game's own installer wrote - the model of a run where
// the settings literal was changed in memory before installing; such settings do not win.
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

    const std::string input((std::istreambuf_iterator<char>(std::cin)), std::istreambuf_iterator<char>());
    std::vector<std::uint64_t> installed{lab36::InstalledMark(install, lab36::kShipped[lab36::kSettings].data)};
    std::string text;
    std::size_t at = 0;
    while (at < input.size())
    {
        std::size_t nl = input.find('\n', at);
        if (nl == std::string::npos)
        {
            nl = input.size();
        }
        const std::string line = input.substr(at, nl - at);
        at = nl + 1;
        if (line.rfind("installed ", 0) == 0)
        {
            std::string settings;
            int hi = -1;
            for (const char c : line.substr(10))
            {
                if (std::isspace(static_cast<unsigned char>(c)))
                {
                    continue;
                }
                const int v = HexValue(c);
                if (v < 0)
                {
                    std::cout << "FAILED: the installed settings must be hex bytes\n";
                    return 2;
                }
                if (hi < 0)
                {
                    hi = v;
                }
                else
                {
                    settings.push_back(static_cast<char>(hi * 16 + v));
                    hi = -1;
                }
            }
            if (hi >= 0)
            {
                std::cout << "FAILED: the installed settings must be hex bytes\n";
                return 2;
            }
            installed.push_back(lab36::InstalledMark(install, settings));
            continue;
        }
        text += line + "\n";
    }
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
    if (!lab36::CheckWin(data, install, installed))
    {
        std::cout << "FAILED: the Hall stays closed\n";
        return 1;
    }
    std::cout << lab36::MakeFlag(install, data) << "\n";
    return 0;
}
