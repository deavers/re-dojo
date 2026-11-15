// ============================================================================
// [Crackme 13] The Archivist's Letters (Tier C+ | Difficulty: 4.6/10)
// ============================================================================
// SKILLS LEARNED:
//   Builds on Crackme 03. Every text of this program is stored encrypted and
//   cut into shards; a letter is glued from shards at run time. The words that
//   open the door are in a letter the program never decrypts and has no row
//   for, so a breakpoint, a memory dump or a patched letter number does not
//   show them: write a script that decrypts every shard in the binary and
//   puts the right ones in order.
//
// Shard j: kShards[j] = {offset in kBlob, length}; key starts at
//   (j * 0x1F + 0x6D) & 0xFF, and for each byte c: plain = c ^ key,
//   key = Rol8(key, 1) ^ c. Letter n = shards kLetters[n][0..] up to 0xFF.
// The sealed letter has no row: its shards are a run of consecutive shard
//   numbers that no row uses, in reading order; junk shards are scattered.
// The input is checked only through two independent 64-bit hashes; the plain
//   words are not compared.
// Exit codes: 0 accepted (flag printed), 1 wrong words, 2 wrong format,
//             3 end of input.
// ============================================================================

#include <cstdint>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

namespace
{

struct Shard
{
    std::uint16_t offset;
    std::uint8_t length;
};

constexpr std::size_t kMaxParts = 11;
constexpr std::uint8_t kEnd = 0xFF;

const std::uint8_t kBlob[] = {
    0x0C, 0xB8, 0x66, 0x3B, 0xC6, 0xF3, 0x83, 0xF8, 0x89, 0x38, 0xC9, 0xF5, 0xF4, 0x2C, 0xE3, 0xC2,
    0xF9, 0xBE, 0x68, 0x72, 0xEE, 0x1C, 0x86, 0x56, 0x31, 0x83, 0x65, 0x61, 0x9D, 0x26, 0xDF, 0x8A,
    0xBB, 0x6B, 0x44, 0x31, 0xFD, 0xA9, 0x62, 0x7E, 0x06, 0x09, 0xB6, 0xAD, 0xF5, 0x12, 0xB9, 0xD7,
    0xFE, 0x0F, 0x44, 0xD3, 0xA9, 0x8D, 0xD1, 0xF9, 0xA4, 0x68, 0xE2, 0x13, 0xB5, 0x6B, 0x57, 0xD8,
    0x88, 0x25, 0xD8, 0x68, 0x1D, 0xB9, 0x7D, 0x26, 0xD2, 0xBE, 0xF5, 0xA7, 0x44, 0x64, 0x4D, 0x59,
    0x5E, 0x44, 0x72, 0x39, 0xEC, 0x84, 0x21, 0xA7, 0x14, 0x85, 0x2A, 0xF7, 0xF2, 0xD7, 0xB6, 0x32,
    0xC8, 0x87, 0xDC, 0x51, 0x73, 0x20, 0x8A, 0xBB, 0xAD, 0x39, 0x76, 0x5C, 0xD3, 0xF5, 0xB2, 0x57,
    0xBC, 0x3F, 0xC4, 0xE9, 0x82, 0x4F, 0x37, 0x39, 0x50, 0x05, 0xDB, 0x89, 0x5B, 0x62, 0x46, 0x1F,
    0x8B, 0x9D, 0x76, 0x7D, 0x01, 0xC3, 0xF1, 0xF8, 0x2D, 0x10, 0x97, 0x09, 0xB7, 0xAD, 0xB4, 0x81,
    0xC4, 0xC4, 0xEB, 0x88, 0x34, 0xDB, 0xF1, 0x34, 0xFF, 0xAC, 0x9C, 0x1C, 0x8B, 0x36, 0x94, 0x44,
    0x17, 0xE6, 0x81, 0xF3, 0x45, 0x5D, 0x76, 0x11, 0x8B, 0x0B, 0xDB, 0x58, 0x2F, 0xD0, 0xC9, 0x93,
    0x82, 0x3E, 0xEE, 0x05, 0xAF, 0x7B, 0x3D, 0xEE, 0x8B, 0x16, 0xCB, 0x69, 0x09, 0xCB, 0xE7, 0xA9,
    0x3C, 0x77, 0xBD, 0x46, 0x7F, 0x6B, 0x89, 0x13, 0xBB, 0x71, 0x16, 0x9B, 0x49, 0x6A, 0x12, 0xF2,
    0x36, 0x24, 0xDD, 0xE8, 0x4A, 0xE2, 0x96, 0x36, 0xFF, 0xE6, 0x83, 0xE9, 0x40, 0xD4, 0x9C, 0xA5,
    0x08, 0xA9, 0x2D, 0xAF, 0x74, 0x9F, 0x0D, 0x1C, 0xBE, 0x9A, 0x17, 0xE7, 0x7C, 0xA2, 0x44, 0x60,
    0x71, 0x3F, 0x85, 0xAF, 0x5C, 0x4E, 0x0E, 0x46, 0x2B, 0xF2, 0xAD, 0x3E, 0x9C, 0x59, 0x06, 0xD2,
    0xEC, 0xBC, 0x7D, 0x0D, 0xF1, 0x46, 0xEA, 0xFC, 0xAE, 0xB4, 0x60, 0x0E, 0xFA, 0x23, 0xD8, 0xD7,
    0xE4, 0x92, 0x0F, 0xCF, 0x04, 0x38, 0xC8, 0xEC, 0x36, 0x7E, 0x25, 0xDE, 0xCF, 0x15, 0x1E, 0x8E,
    0x3C, 0x23, 0xEE, 0x8B, 0x0B, 0xDB, 0x58, 0x6F, 0x53, 0xC1, 0xCB, 0xF2, 0xA3, 0x53, 0x5C, 0x27,
    0xE3, 0xB3, 0x57, 0x47, 0xDD, 0x93, 0xD7, 0xE0, 0x75, 0xC0, 0x02, 0x82, 0x3C, 0xF4, 0x8B, 0x17,
    0x90, 0x72, 0x61, 0x1C, 0x8D, 0x6E, 0x43, 0x7C, 0x6E, 0x3E, 0x86, 0xA2, 0x5B, 0x11, 0x00, 0xB3,
    0x67, 0xE5, 0xD0, 0x54, 0x5B, 0xC5, 0xF3, 0xAA, 0x63, 0x28, 0x9C, 0x65, 0x1A, 0xC4, 0x6C, 0x04,
    0x8B, 0xAB, 0x21, 0xAD, 0x23, 0xFF, 0x74, 0x1B, 0x83, 0x3D, 0x05, 0x6F, 0xAA, 0x0A, 0xCA, 0xBA,
    0x0E, 0x37, 0xDA, 0xC4, 0xE3, 0x31, 0x82, 0x00, 0xB5, 0x75, 0xA2, 0xD3, 0xF3, 0xEA, 0x1A, 0x89,
    0x90, 0xE0, 0x67, 0xBA, 0x26, 0xB4, 0x50, 0x48, 0xB1, 0x20, 0xB6, 0x02, 0xC2, 0xA2, 0x26, 0x73,
    0x3A, 0xDF, 0x59, 0x52, 0x3C, 0x3C, 0x76, 0x0E, 0x83, 0x56, 0xD9, 0xCD, 0xFA, 0xB7, 0x7C, 0xD2,
    0xAC, 0x2A, 0xD4, 0x98, 0x95, 0x66, 0xBE, 0xB8, 0x78, 0x24, 0xA8, 0xCA, 0xCD, 0x92, 0x0A, 0x87,
    0x1A, 0x76, 0x3D, 0xEB, 0x84, 0x29, 0xC6, 0x58, 0x51, 0x5C, 0x4E, 0x08, 0xE8, 0xF4, 0xD6, 0x17,
    0x81, 0x15,
};
const Shard kShards[] = {
    {0, 7}, {7, 8}, {15, 7}, {22, 6}, {28, 6}, {34, 4},
    {38, 7}, {45, 5}, {50, 2}, {52, 2}, {54, 4}, {58, 6},
    {64, 3}, {67, 3}, {70, 8}, {78, 5}, {83, 5}, {88, 5},
    {93, 3}, {96, 8}, {104, 8}, {112, 6}, {118, 7}, {125, 7},
    {132, 5}, {137, 4}, {141, 3}, {144, 6}, {150, 4}, {154, 5},
    {159, 6}, {165, 7}, {172, 7}, {179, 4}, {183, 6}, {189, 5},
    {194, 6}, {200, 1}, {201, 3}, {204, 5}, {209, 3}, {212, 1},
    {213, 4}, {217, 6}, {223, 2}, {225, 8}, {233, 7}, {240, 5},
    {245, 3}, {248, 3}, {251, 5}, {256, 6}, {262, 3}, {265, 8},
    {273, 7}, {280, 5}, {285, 4}, {289, 7}, {296, 8}, {304, 4},
    {308, 3}, {311, 4}, {315, 7}, {322, 4}, {326, 3}, {329, 5},
    {334, 3}, {337, 4}, {341, 5}, {346, 7}, {353, 5}, {358, 4},
    {362, 7}, {369, 4}, {373, 5}, {378, 6}, {384, 5}, {389, 3},
    {392, 2}, {394, 5}, {399, 3}, {402, 4}, {406, 1}, {407, 8},
    {415, 4}, {419, 4}, {423, 6}, {429, 4}, {433, 6}, {439, 4},
    {443, 4}, {447, 3},
};
const std::uint8_t kLetters[][kMaxParts] = {
    {22, 30, 85, 45, 23, 79, 7, 50, 37, 255, 255},
    {69, 17, 16, 42, 28, 11, 71, 38, 20, 48, 255},
    {74, 65, 36, 51, 4, 47, 31, 67, 32, 77, 78},
    {26, 90, 70, 24, 86, 35, 13, 41, 255, 255, 255},
    {72, 84, 76, 18, 43, 6, 3, 8, 255, 255, 255},
    {5, 46, 83, 81, 1, 2, 64, 29, 255, 255, 255},
    {21, 68, 19, 39, 80, 91, 75, 14, 34, 44, 255},
};

constexpr std::uint64_t kDoorHash = 0xCA64BD64D802EDE8ULL; // FNV-1a 64 of "archive|" + the words
constexpr std::uint64_t kDoorMix = 0x322B12414E523E46ULL;  // Mix64 of "archive|" + the words
constexpr std::size_t kRows = sizeof(kLetters) / sizeof(kLetters[0]);
// Read through volatile so the bound check stays in the binary (every call passes a constant below it, and the
// optimiser would otherwise drop the check; a patched letter number must not read past the table).
volatile std::size_t g_RowLimit = kRows;

enum Letter : std::size_t
{
    kBanner = 0,
    kPrompt = 1,
    kRumour = 2,
    kRefused = 3,
    kOpened = 4,
};

std::uint8_t Rol8(std::uint8_t v, int n)
{
    return static_cast<std::uint8_t>((v << n) | (v >> (8 - n)));
}

void DecryptShard(std::size_t j, std::string& out)
{
    std::uint8_t key = static_cast<std::uint8_t>((j * 0x1F + 0x6D) & 0xFF);
    const Shard& s = kShards[j];
    for (std::size_t i = 0; i < s.length; ++i)
    {
        const std::uint8_t c = kBlob[s.offset + i];
        out.push_back(static_cast<char>(c ^ key));
        key = static_cast<std::uint8_t>(Rol8(key, 1) ^ c);
    }
}

std::string Assemble(std::size_t letter)
{
    std::string text;
    if (letter >= g_RowLimit)
    {
        return text;
    }
    for (std::size_t k = 0; k < kMaxParts && kLetters[letter][k] != kEnd; ++k)
    {
        DecryptShard(kLetters[letter][k], text);
    }
    return text;
}

std::uint64_t Fnv1a64(const std::string& text)
{
    std::uint64_t h = 0xCBF29CE484222325ULL;
    for (const unsigned char c : text)
    {
        h ^= c;
        h *= 0x100000001B3ULL;
    }
    return h;
}

// A second 64-bit hash with another structure (multiply, then xorshift): a string that collides in FNV-1a 64
// (meet in the middle) still has to match this one.
std::uint64_t Mix64(const std::string& text)
{
    std::uint64_t h = 0x243F6A8885A308D3ULL;
    for (const unsigned char c : text)
    {
        h = (h ^ c) * 0x9E3779B97F4A7C15ULL;
        h ^= h >> 29;
    }
    return h;
}

// The flag mixes a neutral tag with the words.
std::string MakeFlag(const std::string& words)
{
    std::ostringstream out;
    out << "FLAG{CM13_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0')
        << Fnv1a64("cm13|" + words) << "}";
    return out.str();
}

} // namespace

int main()
{
    std::cout << "====================================================================\n";
    std::cout << Assemble(kBanner) << "\n";
    std::cout << "====================================================================\n";
    std::cout << Assemble(kRumour) << "\n";
    std::cout << Assemble(kPrompt) << std::flush;

    std::string words;
    if (!std::getline(std::cin, words))
    {
        std::cout << "\n>> No words.\n";
        return 3;
    }
    if (!words.empty() && words.back() == '\r')
    {
        words.pop_back();
    }
    bool printable = !words.empty() && words.size() <= 64;
    for (const unsigned char c : words)
    {
        printable = printable && c >= 0x20 && c < 0x7F;
    }
    if (!printable)
    {
        std::cout << ">> [FAILED] Wrong format.\n";
        return 2;
    }
    const std::string keyed = "archive|" + words;
    const bool fnvOk = Fnv1a64(keyed) == kDoorHash;
    const bool mixOk = Mix64(keyed) == kDoorMix;
    if (!(fnvOk && mixOk))
    {
        std::cout << Assemble(kRefused) << "\n";
        return 1;
    }
    std::cout << "\n********************************************************************\n";
    std::cout << Assemble(kOpened) << "\n";
    std::cout << "  " << MakeFlag(words) << "\n";
    std::cout << "********************************************************************\n";
    return 0;
}
