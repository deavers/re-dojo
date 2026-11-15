// ============================================================================
// [Crackme 14] The Signal Tower (Tier B | Difficulty: 5.3/10)
// ============================================================================
// SKILLS LEARNED:
//   Builds on Crackme 11. Every command goes through one big switch that the
//   compiler turns into a jump table. Recover which case does what (and which
//   cases trip the alarm), how a typed character becomes a case number, then
//   plan a command line that sets the tower's dials to the signal and sends it.
//
// Dials d[0..3] start as the bytes of CHALLENGE (d[0] = lowest byte).
// Command character c (0x21..0x7E): case = (c - 0x21) ^ r, where r starts at
//   (CHALLENGE >> 3) & 0x1F; after each command r = (r * 5 + case + 3) & 0x1F.
// Cases 0..31 are listed in Dispatch(); cases 1, 13, 22 and 29 and anything
//   above 31 fall to the default branch (alarm). Case 31 sends the signal and
//   must be the last command. Win: sent, no alarm, dials == kSignal.
// Exit codes: 0 accepted (flag printed), 1 the signal is wrong,
//             2 wrong format, 3 end of input.
// ============================================================================

#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <sstream>
#include <string>

namespace
{

constexpr std::size_t kMaxCommands = 96;
const std::uint8_t kSignal[4] = {0x54, 0x4F, 0x57, 0x52};

struct Tower
{
    std::uint8_t d[4];
    bool alarm;
    bool sent;
};

std::uint8_t Rol8(std::uint8_t v, int n)
{
    return static_cast<std::uint8_t>((v << n) | (v >> (8 - n)));
}

void Dispatch(Tower& t, unsigned which)
{
    std::uint8_t* d = t.d;
    if (t.sent)
    {
        t.alarm = true; // nothing may follow the signal
    }
    switch (which)
    {
    case 0:
        d[0] = static_cast<std::uint8_t>(d[0] + 1);
        break;
    case 2:
        d[1] = static_cast<std::uint8_t>(d[1] + 1);
        break;
    case 3:
        d[0] = Rol8(d[0], 1);
        break;
    case 4:
        d[2] = static_cast<std::uint8_t>(d[2] + 1);
        break;
    case 5:
        d[1] = Rol8(d[1], 1);
        break;
    case 6:
        d[3] = static_cast<std::uint8_t>(d[3] + 1);
        break;
    case 7:
    {
        const std::uint8_t x = d[0];
        d[0] = d[3];
        d[3] = x;
        break;
    }
    case 8:
        d[1] = static_cast<std::uint8_t>(d[1] ^ d[2]);
        break;
    case 9:
        d[2] = Rol8(d[2], 1);
        break;
    case 10:
        d[2] = static_cast<std::uint8_t>(d[2] - 3);
        break;
    case 11:
        d[3] = Rol8(d[3], 1);
        break;
    case 12:
        d[0] = static_cast<std::uint8_t>(d[0] ^ 0xA5);
        break;
    case 14:
        d[3] = static_cast<std::uint8_t>(d[3] + d[1]);
        break;
    case 15:
    {
        const std::uint8_t x = d[0];
        d[0] = d[1];
        d[1] = d[2];
        d[2] = d[3];
        d[3] = x;
        break;
    }
    case 16:
        d[1] = static_cast<std::uint8_t>(~d[1]);
        break;
    case 17:
        t.alarm = true; // tripwire
        break;
    case 18:
        d[2] = static_cast<std::uint8_t>(d[2] ^ 0x3C);
        break;
    case 19:
        d[0] = static_cast<std::uint8_t>(d[0] - d[2]);
        break;
    case 20:
        d[3] = Rol8(d[3], 3);
        break;
    case 21:
        d[0] = 0;
        d[1] = 0;
        t.alarm = true; // tripwire that also clears two dials
        break;
    case 23:
        d[1] = static_cast<std::uint8_t>(d[1] + 0x11);
        break;
    case 24:
        d[2] = Rol8(d[2], 4);
        break;
    case 25:
        d[0] = static_cast<std::uint8_t>(d[0] + d[1] + d[2]);
        break;
    case 26:
        d[3] = static_cast<std::uint8_t>(d[3] ^ 0x81);
        break;
    case 27:
        d[1] = static_cast<std::uint8_t>(d[1] - 1);
        break;
    case 28:
        d[2] = static_cast<std::uint8_t>(d[2] + d[0]);
        break;
    case 30:
        d[0] = Rol8(d[0], 7);
        break;
    case 31:
        t.sent = true;
        break;
    default:
        t.alarm = true;
        break;
    }
}

// The flag mixes a neutral tag with the challenge and the dials read after the signal was sent.
std::string MakeFlag(std::uint32_t challenge, const Tower& t)
{
    std::ostringstream seal;
    seal << "cm14|" << std::hex << std::uppercase << std::setfill('0') << std::setw(8) << challenge << "|";
    for (const std::uint8_t x : t.d)
    {
        seal << std::setw(2) << static_cast<unsigned>(x);
    }
    std::uint64_t h = 0xCBF29CE484222325ULL;
    for (const unsigned char ch : seal.str())
    {
        h ^= ch;
        h *= 0x100000001B3ULL;
    }
    std::ostringstream out;
    out << "FLAG{CM14_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << h << "}";
    return out.str();
}

} // namespace

int main()
{
    std::random_device rd;
    const std::uint32_t challenge = static_cast<std::uint32_t>(rd());
    std::cout << "====================================================================\n";
    std::cout << "  [CRACKME 14 | TIER B] THE SIGNAL TOWER\n";
    std::cout << "====================================================================\n";
    std::cout << "CHALLENGE: " << std::hex << std::uppercase << std::setw(8) << std::setfill('0') << challenge
              << std::dec << std::setfill(' ') << std::endl;
    std::cout << "Operate the tower (one line of commands): " << std::flush;

    std::string line;
    if (!std::getline(std::cin, line))
    {
        std::cout << "\n>> No commands.\n";
        return 3;
    }
    if (!line.empty() && line.back() == '\r')
    {
        line.pop_back();
    }
    bool ok = !line.empty() && line.size() <= kMaxCommands;
    for (const unsigned char c : line)
    {
        ok = ok && c >= 0x21 && c <= 0x7E;
    }
    if (!ok)
    {
        std::cout << ">> [FAILED] Wrong format.\n";
        return 2;
    }

    Tower t{};
    for (int i = 0; i < 4; ++i)
    {
        t.d[i] = static_cast<std::uint8_t>(challenge >> (8 * i));
    }
    unsigned r = (challenge >> 3) & 0x1F;
    for (const unsigned char c : line)
    {
        const unsigned which = (c - 0x21u) ^ r;
        Dispatch(t, which);
        r = (r * 5 + which + 3) & 0x1F;
    }

    bool same = true;
    for (int i = 0; i < 4; ++i)
    {
        same = same && t.d[i] == kSignal[i];
    }
    if (!t.sent || t.alarm || !same)
    {
        std::cout << ">> [FAILED] The far tower sees nothing it understands.\n";
        return 1;
    }
    std::cout << "\n********************************************************************\n";
    std::cout << "  [CRACKME 14 SOLVED - TIER B CLEARED!]\n";
    std::cout << "  " << MakeFlag(challenge, t) << "\n";
    std::cout << "********************************************************************\n";
    return 0;
}
