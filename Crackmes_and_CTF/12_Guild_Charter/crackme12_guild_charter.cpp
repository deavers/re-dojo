// ============================================================================
// [Crackme 12] The Guild Charter (Tier C+ | Difficulty: 4.4/10)
// ============================================================================
// SKILLS LEARNED:
//   Builds on Crackme 04 and Lab 24. A licence key is text, but it carries a
//   packed binary record: an expiry date in bit fields, a set of feature flags
//   and the machine it was issued for. Recover the alphabet, the scrambling,
//   the checksum and every rule, then issue a charter for this machine.
//
// Key: GUILD-XXXXX-XXXXX-XXXXX-XXXXX, 20 symbols of kAlphabet (5 bits each,
//   most significant first) = 12 bytes + 4 zero bits. Bytes, after XOR with
//   the keystream of Keystream(machine):
//   +0x00 u8 version = 2
//   +0x01 u16 expiry (little-endian): bits 0..4 day, 5..8 month, 9..15 year - 2020
//   +0x03 u16 features (little-endian): exactly the rights the guild asks for
//   +0x05 u32 machine (little-endian) = CHALLENGE
//   +0x09 u8 any
//   +0x0A u16 CRC-16/CCITT (poly 0x1021, init 0xFFFF, big-endian) of bytes 0x00..0x09
// The expiry must be a real date, not before today and at most 365 days later.
// "Today" is this run's date: kRelease + (machine >> 8) % 300 days.
// Exit codes: 0 accepted (flag printed), 1 the charter is refused,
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

const char kAlphabet[] = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"; // 32 symbols, no I O 0 1

struct Right
{
    std::uint16_t mask;
    const char* name;
};

const Right kRights[] = {
    {0x0001, "Trial"},  {0x0002, "Ledger"},  {0x0008, "Forge"},   {0x0020, "Archive"},
    {0x0100, "Courier"}, {0x0400, "Vault"}, {0x2000, "Council"},
};

constexpr std::uint16_t kAsked = 0x0002 | 0x0020 | 0x0100; // Ledger, Archive, Courier = 0x0122
constexpr std::uint8_t kVersion = 2;
constexpr int kRelease = 2263;   // 2026-03-13 as days since 2020-01-01
constexpr int kMaxTerm = 365;

// Days since 2020-01-01 for a proleptic Gregorian date (month 1..12).
int DaysFromCivil(int y, int m, int d)
{
    y -= m <= 2 ? 1 : 0;
    const int era = (y >= 0 ? y : y - 399) / 400;
    const int yoe = y - era * 400;
    const int doy = (153 * (m + (m > 2 ? -3 : 9)) + 2) / 5 + d - 1;
    const int doe = yoe * 365 + yoe / 4 - yoe / 100 + doy;
    return era * 146097 + doe - 737730; // 737730 = days from 0000-03-01 to 2020-01-01
}

void CivilFromDays(int z, int& y, int& m, int& d)
{
    z += 737730;
    const int era = (z >= 0 ? z : z - 146096) / 146097;
    const int doe = z - era * 146097;
    const int yoe = (doe - doe / 1460 + doe / 36524 - doe / 146096) / 365;
    const int doy = doe - (365 * yoe + yoe / 4 - yoe / 100);
    const int mp = (5 * doy + 2) / 153;
    d = doy - (153 * mp + 2) / 5 + 1;
    m = mp < 10 ? mp + 3 : mp - 9;
    y = yoe + era * 400 + (m <= 2 ? 1 : 0);
}

bool IsRealDate(int y, int m, int d)
{
    if (m < 1 || m > 12 || d < 1)
    {
        return false;
    }
    static const int kDays[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    const bool leap = (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;
    return d <= kDays[m - 1] + ((m == 2 && leap) ? 1 : 0);
}

struct Keystream
{
    std::uint32_t s;
    explicit Keystream(std::uint32_t machine) : s((machine ^ 0x5EED1234u) | 1u) {}
    std::uint8_t Next()
    {
        s ^= s << 13;
        s ^= s >> 17;
        s ^= s << 5;
        return static_cast<std::uint8_t>(s >> 24);
    }
};

std::uint16_t Crc16Ccitt(const std::uint8_t* p, std::size_t n)
{
    std::uint16_t crc = 0xFFFF;
    for (std::size_t i = 0; i < n; ++i)
    {
        crc = static_cast<std::uint16_t>(crc ^ (p[i] << 8));
        for (int b = 0; b < 8; ++b)
        {
            crc = static_cast<std::uint16_t>((crc & 0x8000) ? ((crc << 1) ^ 0x1021) : (crc << 1));
        }
    }
    return crc;
}

// Text -> 12 bytes; false = wrong format (prefix, dashes, symbol outside the alphabet, padding bits set).
bool Decode(const std::string& text, std::uint8_t out[12])
{
    if (text.size() != 29 || text.compare(0, 6, "GUILD-") != 0)
    {
        return false;
    }
    std::uint64_t hi = 0; // first 60 bits
    std::uint64_t lo = 0; // last 40 bits
    int n = 0;
    for (std::size_t i = 6; i < text.size(); ++i)
    {
        if (i == 11 || i == 17 || i == 23)
        {
            if (text[i] != '-')
            {
                return false;
            }
            continue;
        }
        char c = text[i];
        if (c >= 'a' && c <= 'z')
        {
            c = static_cast<char>(c - 'a' + 'A');
        }
        int v = -1;
        for (int k = 0; k < 32; ++k)
        {
            if (kAlphabet[k] == c)
            {
                v = k;
            }
        }
        if (v < 0)
        {
            return false;
        }
        if (n < 12)
        {
            hi = (hi << 5) | static_cast<std::uint64_t>(v);
        }
        else
        {
            lo = (lo << 5) | static_cast<std::uint64_t>(v);
        }
        ++n;
    }
    if ((lo & 0xF) != 0)
    {
        return false;
    }
    lo >>= 4; // 36 data bits
    for (int i = 0; i < 7; ++i)
    {
        out[i] = static_cast<std::uint8_t>(hi >> (52 - 8 * i));
    }
    // byte 7 = low 4 bits of hi + top 4 bits of lo
    out[7] = static_cast<std::uint8_t>(((hi & 0xF) << 4) | (lo >> 32));
    for (int i = 0; i < 4; ++i)
    {
        out[8 + i] = static_cast<std::uint8_t>(lo >> (24 - 8 * i));
    }
    return true;
}

// The flag mixes a neutral tag with the machine and the rights read from the charter.
std::string MakeFlag(std::uint32_t machine, std::uint16_t rights)
{
    std::ostringstream seal;
    seal << "cm12|" << std::hex << std::uppercase << std::setw(8) << std::setfill('0') << machine << "|"
         << std::setw(4) << rights;
    std::uint64_t h = 0xCBF29CE484222325ULL;
    for (const unsigned char ch : seal.str())
    {
        h ^= ch;
        h *= 0x100000001B3ULL;
    }
    std::ostringstream out;
    out << "FLAG{CM12_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << h << "}";
    return out.str();
}

} // namespace

int main()
{
    std::random_device rd;
    const std::uint32_t machine = static_cast<std::uint32_t>(rd());
    const int today = kRelease + static_cast<int>((machine >> 8) % 300);
    int ty = 0;
    int tm = 0;
    int td = 0;
    CivilFromDays(today, ty, tm, td);

    std::cout << "====================================================================\n";
    std::cout << "  [CRACKME 12 | TIER C+] THE GUILD CHARTER\n";
    std::cout << "====================================================================\n";
    std::cout << "CHALLENGE: " << std::hex << std::uppercase << std::setw(8) << std::setfill('0') << machine
              << std::dec << std::setfill(' ') << std::endl;
    std::cout << "Today: " << ty << "-" << std::setw(2) << std::setfill('0') << tm << "-" << std::setw(2) << td
              << std::setfill(' ') << "\n";
    std::cout << "The guild asks for: Ledger, Archive, Courier.\n";
    std::cout << "Present a charter GUILD-XXXXX-XXXXX-XXXXX-XXXXX: " << std::flush;

    std::string text;
    if (!(std::cin >> text))
    {
        std::cout << "\n>> No charter.\n";
        return 3;
    }
    std::uint8_t b[12] = {};
    if (!Decode(text, b))
    {
        std::cout << ">> [FAILED] Wrong format. Expected GUILD-XXXXX-XXXXX-XXXXX-XXXXX.\n";
        return 2;
    }
    Keystream ks(machine);
    for (std::uint8_t& x : b)
    {
        x = static_cast<std::uint8_t>(x ^ ks.Next());
    }

    // Every rule is checked; one verdict at the end.
    const unsigned expiry = b[1] | (b[2] << 8);
    const std::uint16_t rights = static_cast<std::uint16_t>(b[3] | (b[4] << 8));
    const std::uint32_t owner = static_cast<std::uint32_t>(b[5]) | (static_cast<std::uint32_t>(b[6]) << 8) |
                                (static_cast<std::uint32_t>(b[7]) << 16) | (static_cast<std::uint32_t>(b[8]) << 24);
    const int ey = 2020 + static_cast<int>(expiry >> 9);
    const int em = static_cast<int>((expiry >> 5) & 0xF);
    const int ed = static_cast<int>(expiry & 0x1F);
    const bool real = IsRealDate(ey, em, ed);
    const int until = real ? DaysFromCivil(ey, em, ed) : 0;

    unsigned bad = 0;
    bad |= (b[0] != kVersion) ? 1u : 0u;
    bad |= (Crc16Ccitt(b, 10) != ((b[10] << 8) | b[11])) ? 2u : 0u;
    bad |= (owner != machine) ? 4u : 0u;
    bad |= real ? 0u : 8u;
    bad |= (until < today || until > today + kMaxTerm) ? 16u : 0u;
    bad |= (rights != kAsked) ? 32u : 0u;
    if (bad != 0)
    {
        std::cout << ">> [FAILED] The guild does not honour this charter.\n";
        return 1;
    }
    std::cout << "\n  Rights granted:";
    for (const Right& r : kRights)
    {
        if (rights & r.mask)
        {
            std::cout << " " << r.name;
        }
    }
    std::cout << "\n********************************************************************\n";
    std::cout << "  [CRACKME 12 SOLVED - TIER C+ CLEARED!]\n";
    std::cout << "  " << MakeFlag(machine, rights) << "\n";
    std::cout << "********************************************************************\n";
    return 0;
}
