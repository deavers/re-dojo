// ============================================================================
// [Lab 26] The Pilgrim's Ledger (Tier D+ | Difficulty: 3.2/10)
// ============================================================================
// PURPOSE:
//   Builds on Lab 24 (bit flags) and CM 03 (XOR and rotation). The game keeps
//   its progress in a save file. Read the file format from the code, change the
//   save so that the game accepts it and the pilgrim becomes a legend, then
//   load it.
//
// QUEST OBJECTIVES (the legend needs ALL of them, from a loaded save):
//   1. Gold exactly 1,000,000
//   2. Level exactly 50
//   3. The Sky Key in hand, the King's favour kept, no curse
//
// Exit codes: 0 legend (flag printed), 3 quit / end of input.
// ============================================================================

#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>
#include <random>
#include <string>
#include <vector>

#include "lab26_core.hpp"

namespace
{

const char* const kSavePath = "lab26.sav";

void PrintState(const lab26::Hero& h)
{
    std::cout << "\n====================================================================\n";
    std::cout << "  [LAB 26 | TIER D+] THE PILGRIM'S LEDGER\n";
    std::cout << "====================================================================\n";
    std::cout << "   " << h.name << ": gold " << h.gold << ", level " << h.level << ", HP " << h.hp << "\n";
    std::cout << "   King's favour: " << ((h.flags & lab26::kFlagKingsFavour) ? "yes" : "no")
              << "   Sky Key: " << ((h.flags & lab26::kFlagSkyKey) ? "yes" : "no")
              << "   Curse: " << ((h.flags & lab26::kFlagCursed) ? "yes" : "none") << "\n";
    std::cout << "--------------------------------------------------------------------\n";
    std::cout << "  Legend needs: gold 1000000, level 50, the Sky Key, the favour, no curse\n";
}

} // namespace

int main()
{
    std::random_device rd;
    lab26::Game game = lab26::NewGame(static_cast<std::uint32_t>(rd()));

    std::cout << "Select Training Mode:\n";
    std::cout << "  [1] Apprentice Mode (Shows where the ledger is written)\n";
    std::cout << "  [2] Hardcore Mode   (Just the game)\n> ";
    int mode = 1;
    if (!(std::cin >> mode))
    {
        return 3;
    }
    const bool apprentice = (mode != 2);

    while (true)
    {
        PrintState(game.hero);
        std::cout << "Actions:\n";
        std::cout << "  [1] Work at the docks  (+5 gold)\n";
        std::cout << "  [2] Train              (+1 level)\n";
        std::cout << "  [3] Write the ledger   (save)\n";
        std::cout << "  [4] Read the ledger    (load)\n";
        std::cout << "  [0] Quit\n> ";
        int choice = 0;
        if (!(std::cin >> choice) || choice == 0)
        {
            std::cout << "The pilgrim rests.\n";
            return 3;
        }
        game.hero.playtime += 60;
        if (choice == 1 && game.hero.gold + 5 <= lab26::kGoldCap)
        {
            game.hero.gold += 5;
        }
        else if (choice == 2 && game.hero.level < lab26::kLevelCap)
        {
            game.hero.level = static_cast<std::uint16_t>(game.hero.level + 1);
        }
        else if (choice == 3)
        {
            const std::vector<unsigned char> file = lab26::Serialize(game);
            std::ofstream out(kSavePath, std::ios::binary);
            out.write(reinterpret_cast<const char*>(file.data()), static_cast<std::streamsize>(file.size()));
            std::cout << ">> The ledger is written.";
            if (apprentice)
            {
                std::cout << " (" << std::filesystem::absolute(kSavePath).string() << ")";
            }
            std::cout << "\n";
        }
        else if (choice == 4)
        {
            std::ifstream in(kSavePath, std::ios::binary);
            if (!in)
            {
                std::cout << ">> There is no ledger to read.\n";
                continue;
            }
            const std::vector<unsigned char> file((std::istreambuf_iterator<char>(in)), std::istreambuf_iterator<char>());
            lab26::Hero loaded{};
            if (!lab26::Load(file, game.session, loaded))
            {
                std::cout << ">> The ledger cannot be read.\n";
            }
            else
            {
                game.hero = loaded;
                game.hero.name[sizeof(game.hero.name) - 1] = 0;
                std::cout << ">> The ledger is read.\n";
                if (lab26::CheckWin(game.hero))
                {
                    std::cout << "\n********************************************************************\n";
                    std::cout << "  [QUEST COMPLETE - TIER D+ CLEARED!] The pilgrim becomes a legend.\n";
                    std::cout << "  " << lab26::MakeFlag(game.session, game.hero) << "\n";
                    std::cout << "********************************************************************\n";
                    return 0;
                }
            }
        }
    }
}
