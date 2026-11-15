// ============================================================================
// [Lab 36] The Hall of Crowns (Tier C | Difficulty: 4.3/10)
// ============================================================================
// PURPOSE:
//   Builds on Lab 26 (save file) and CM 04 (binary license file). The game
//   keeps its data files in one archive. Read the archive format from the
//   code, change one file inside it, pack the archive again so that the game
//   accepts it, and load it.
//
// QUEST OBJECTIVES (the Hall admits you when the loaded archive gives ALL of them):
//   1. Difficulty: legend, hardcore oath taken, language English, developer menu on
//   2. Every other file in the archive exactly as shipped
//
// Exit codes: 0 admitted (flag printed), 3 quit / end of input.
// ============================================================================

#include <array>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>
#include <map>
#include <random>
#include <string>
#include <vector>

#include "lab36_core.hpp"

namespace
{

const char* const kArchivePath = "lab36.pak";

std::string Setting(const std::map<std::string, std::string>& s, const std::string& key)
{
    const auto it = s.find(key);
    return it == s.end() ? "-" : it->second;
}

void PrintState(const std::map<std::string, std::string>& s)
{
    std::cout << "\n====================================================================\n";
    std::cout << "  [LAB 36 | TIER C] THE HALL OF CROWNS\n";
    std::cout << "====================================================================\n";
    std::cout << "   Difficulty: " << Setting(s, "difficulty") << "   Hardcore oath: " << Setting(s, "hardcore")
              << "   Language: " << Setting(s, "language") << "   Developer menu: " << Setting(s, "devmenu") << "\n";
    std::cout << "--------------------------------------------------------------------\n";
    std::cout << "  The Hall admits only: difficulty legend, hardcore 1, language en, developer menu 1\n";
}

} // namespace

int main()
{
    std::random_device rd;
    const std::uint32_t install = static_cast<std::uint32_t>(rd());

    std::cout << "Select Training Mode:\n";
    std::cout << "  [1] Apprentice Mode (Shows where the archive is written)\n";
    std::cout << "  [2] Hardcore Mode   (Just the game)\n> ";
    int mode = 1;
    if (!(std::cin >> mode))
    {
        return 3;
    }
    const bool apprentice = (mode != 2);

    std::map<std::string, std::string> settings;
    lab36::ParseSettings(lab36::kShipped[lab36::kSettings].data, settings);
    std::vector<std::uint64_t> installed; // InstalledMark of every settings text this run's installer wrote
    while (true)
    {
        PrintState(settings);
        std::cout << "Actions:\n";
        std::cout << "  [1] Install the game data (writes the archive)\n";
        std::cout << "  [2] Load the game data    (reads the archive)\n";
        std::cout << "  [0] Quit\n> ";
        int choice = 0;
        if (!(std::cin >> choice) || choice == 0)
        {
            std::cout << "The Hall closes its doors.\n";
            return 3;
        }
        if (choice == 1)
        {
            std::string packed;
            const std::vector<unsigned char> file = lab36::BuildShipped(install, &packed);
            installed.push_back(lab36::InstalledMark(install, packed));
            std::ofstream out(kArchivePath, std::ios::binary);
            out.write(reinterpret_cast<const char*>(file.data()), static_cast<std::streamsize>(file.size()));
            std::cout << ">> The game data is installed.";
            if (apprentice)
            {
                std::cout << " (" << std::filesystem::absolute(kArchivePath).string() << ")";
            }
            std::cout << "\n";
        }
        else if (choice == 2)
        {
            std::ifstream in(kArchivePath, std::ios::binary);
            if (!in)
            {
                std::cout << ">> There is no archive to read.\n";
                continue;
            }
            const std::vector<unsigned char> file((std::istreambuf_iterator<char>(in)), std::istreambuf_iterator<char>());
            std::array<std::string, lab36::kEntryCount> data;
            std::map<std::string, std::string> loaded;
            if (!lab36::Load(file, install, data) || !lab36::ParseSettings(data[lab36::kSettings], loaded))
            {
                std::cout << ">> The archive cannot be read.\n";
                continue;
            }
            settings = loaded;
            std::cout << ">> The game data is loaded.\n";
            if (lab36::CheckWin(data, install, installed))
            {
                std::cout << "\n********************************************************************\n";
                std::cout << "  [QUEST COMPLETE - TIER C CLEARED!] The Hall of Crowns admits you.\n";
                std::cout << "  " << lab36::MakeFlag(install, data) << "\n";
                std::cout << "********************************************************************\n";
                return 0;
            }
        }
    }
}
