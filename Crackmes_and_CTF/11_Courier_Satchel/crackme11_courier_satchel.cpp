// ============================================================================
// [Crackme 11] The Courier's Satchel (Tier D+ | Difficulty: 3.4/10)
// ============================================================================
// SKILLS LEARNED:
//   Builds on Crackme 03. The input is a binary message (typed as hex), not a
//   password: recover the record layout from the parser, the rules on each
//   record and the checksum, then build a message for this run's courier.
//
// Message: u8 version, then records { u8 type, u8 length, value[length] }.
//   0x01 courier  u32 little-endian = CHALLENGE
//   0x02 town     ASCII name = kTowns[(courier >> 5) % 7]
//   0x03 note     any bytes, ignored
//   0x04 cargo    nested records { 0x41, 3, u8 item, u16 qty little-endian },
//                 exactly the items of kManifest, any order
//   0xFF seal     last record, u32 big-endian = Adler-32 (mod 65521) of every
//                 byte before this record
//   Top-level types appear once each, in ascending order.
// Exit codes: 0 accepted (flag printed), 1 the message is refused,
//             2 malformed message, 3 end of input.
// ============================================================================

#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <sstream>
#include <string>
#include <vector>

namespace
{

constexpr std::uint8_t kVersion = 0x03;
constexpr std::size_t kMaxMessage = 256;

const char* const kTowns[7] = {"Ashford", "Brindle", "Coldwater", "Dunmere", "Eastvale", "Foxhollow", "Greymoor"};

struct ManifestLine
{
    std::uint8_t item;
    std::uint16_t qty;
};

const ManifestLine kManifest[3] = {{0x13, 40}, {0x2A, 7}, {0x37, 300}};

enum : std::uint8_t
{
    kCourier = 0x01,
    kTown = 0x02,
    kNote = 0x03,
    kCargo = 0x04,
    kItem = 0x41,
    kSeal = 0xFF,
};

struct Record
{
    std::uint8_t type;
    std::size_t at;     // offset of the type byte
    std::size_t value;  // offset of the value
    std::size_t length;
};

int HexDigit(char c)
{
    if (c >= '0' && c <= '9')
    {
        return c - '0';
    }
    if (c >= 'a' && c <= 'f')
    {
        return c - 'a' + 10;
    }
    if (c >= 'A' && c <= 'F')
    {
        return c - 'A' + 10;
    }
    return -1;
}

bool ParseHex(const std::string& text, std::vector<std::uint8_t>& out)
{
    int high = -1;
    for (const char c : text)
    {
        if (c == ' ' || c == '\t' || c == '\r')
        {
            continue;
        }
        const int d = HexDigit(c);
        if (d < 0)
        {
            return false;
        }
        if (high < 0)
        {
            high = d;
        }
        else
        {
            out.push_back(static_cast<std::uint8_t>(high * 16 + d));
            high = -1;
        }
    }
    return high < 0 && !out.empty() && out.size() <= kMaxMessage;
}

// Splits [begin, end) into records; false = malformed (a record runs past the end).
bool Split(const std::vector<std::uint8_t>& m, std::size_t begin, std::size_t end, std::vector<Record>& out)
{
    std::size_t at = begin;
    while (at < end)
    {
        if (end - at < 2)
        {
            return false;
        }
        const std::size_t length = m[at + 1];
        if (end - at - 2 < length)
        {
            return false;
        }
        out.push_back({m[at], at, at + 2, length});
        at += 2 + length;
    }
    return true;
}

std::uint32_t Adler32(const std::vector<std::uint8_t>& m, std::size_t count)
{
    std::uint32_t a = 1;
    std::uint32_t b = 0;
    for (std::size_t i = 0; i < count; ++i)
    {
        a = (a + m[i]) % 65521;
        b = (b + a) % 65521;
    }
    return (b << 16) | a;
}

std::uint32_t U32le(const std::vector<std::uint8_t>& m, std::size_t at)
{
    return static_cast<std::uint32_t>(m[at]) | (static_cast<std::uint32_t>(m[at + 1]) << 8) |
           (static_cast<std::uint32_t>(m[at + 2]) << 16) | (static_cast<std::uint32_t>(m[at + 3]) << 24);
}

std::uint32_t U32be(const std::vector<std::uint8_t>& m, std::size_t at)
{
    return (static_cast<std::uint32_t>(m[at]) << 24) | (static_cast<std::uint32_t>(m[at + 1]) << 16) |
           (static_cast<std::uint32_t>(m[at + 2]) << 8) | static_cast<std::uint32_t>(m[at + 3]);
}

// Compares every byte up to the longer length (no early exit).
bool SameText(const std::string& a, const char* b)
{
    const std::string want(b);
    unsigned diff = static_cast<unsigned>(a.size() ^ want.size());
    for (std::size_t i = 0; i < 16; ++i)
    {
        const unsigned x = i < a.size() ? static_cast<unsigned char>(a[i]) : 0u;
        const unsigned y = i < want.size() ? static_cast<unsigned char>(want[i]) : 0u;
        diff |= x ^ y;
    }
    return diff == 0 && a.size() <= 16;
}

// The flag mixes a neutral tag with the courier, the town and the cargo total read from the message.
std::string MakeFlag(std::uint32_t courier, const std::string& town, unsigned total)
{
    std::ostringstream seal;
    seal << "cm11|" << std::hex << std::uppercase << std::setw(8) << std::setfill('0') << courier << "|" << town
         << "|" << std::dec << total;
    std::uint64_t h = 0xCBF29CE484222325ULL;
    for (const unsigned char ch : seal.str())
    {
        h ^= ch;
        h *= 0x100000001B3ULL;
    }
    std::ostringstream out;
    out << "FLAG{CM11_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << h << "}";
    return out.str();
}

} // namespace

int main()
{
    std::random_device rd;
    const std::uint32_t challenge = static_cast<std::uint32_t>(rd());
    std::cout << "====================================================================\n";
    std::cout << "  [CRACKME 11 | TIER D+] THE COURIER'S SATCHEL\n";
    std::cout << "====================================================================\n";
    std::cout << "CHALLENGE: " << std::hex << std::uppercase << std::setw(8) << std::setfill('0') << challenge
              << std::dec << std::setfill(' ') << std::endl;
    std::cout << "Hand over the courier's message (hex): " << std::flush;

    std::string text;
    if (!std::getline(std::cin, text))
    {
        std::cout << "\n>> No message.\n";
        return 3;
    }
    std::vector<std::uint8_t> m;
    std::vector<Record> top;
    if (!ParseHex(text, m) || !Split(m, 1, m.size(), top))
    {
        std::cout << ">> [FAILED] Malformed message.\n";
        return 2;
    }

    // Grammar: known types only, once each; cargo holds item records of 3 bytes.
    bool seen[256] = {};
    std::vector<Record> items;
    for (const Record& r : top)
    {
        const bool known = r.type == kCourier || r.type == kTown || r.type == kNote || r.type == kCargo ||
                           r.type == kSeal;
        if (!known || seen[r.type])
        {
            std::cout << ">> [FAILED] Malformed message.\n";
            return 2;
        }
        seen[r.type] = true;
        if (r.type == kCargo)
        {
            if (!Split(m, r.value, r.value + r.length, items))
            {
                std::cout << ">> [FAILED] Malformed message.\n";
                return 2;
            }
        }
    }
    for (const Record& it : items)
    {
        if (it.type != kItem || it.length != 3)
        {
            std::cout << ">> [FAILED] Malformed message.\n";
            return 2;
        }
    }

    // Rules: every one is checked, one verdict at the end.
    unsigned bad = 0;
    bad |= (m[0] != kVersion) ? 1u : 0u;
    std::uint8_t last = 0;
    std::uint32_t courier = 0;
    std::string town;
    unsigned total = 0;
    bool sealOk = false;
    for (std::size_t i = 0; i < top.size(); ++i)
    {
        const Record& r = top[i];
        bad |= (i > 0 && r.type <= last) ? 2u : 0u;
        last = r.type;
        if (r.type == kCourier)
        {
            if (r.length == 4)
            {
                courier = U32le(m, r.value);
            }
            else
            {
                bad |= 4u;
            }
        }
        else if (r.type == kTown)
        {
            town.assign(reinterpret_cast<const char*>(m.data() + r.value), r.length);
        }
        else if (r.type == kSeal)
        {
            const bool lastRecord = (i + 1 == top.size());
            const std::uint32_t want = Adler32(m, r.at);
            sealOk = lastRecord && r.length == 4 && U32be(m, r.value) == want;
        }
    }
    bad |= (courier != challenge) ? 8u : 0u;
    bad |= SameText(town, kTowns[(courier >> 5) % 7]) ? 0u : 16u;
    bad |= sealOk ? 0u : 32u;
    bad |= seen[kCargo] ? 0u : 64u;

    // Every line is compared with every manifest entry, without branching on a partial match.
    unsigned found = 0;
    for (const Record& it : items)
    {
        const unsigned id = m[it.value];
        const unsigned qty = m[it.value + 1] | (m[it.value + 2] << 8);
        unsigned listed = 0;
        for (unsigned k = 0; k < 3; ++k)
        {
            const unsigned diff = (kManifest[k].item ^ id) | (kManifest[k].qty ^ qty) | (found & (1u << k));
            const unsigned hit = ((diff | (0u - diff)) >> 31) ^ 1u; // 1 when diff == 0
            found |= hit << k;
            listed |= hit;
        }
        bad |= (listed ^ 1u) << 7;
        total += qty;
    }
    bad |= (found == 7u) ? 0u : 256u;

    if (bad != 0)
    {
        std::cout << ">> [FAILED] The courier is turned away at the gate.\n";
        return 1;
    }
    std::cout << "\n********************************************************************\n";
    std::cout << "  [CRACKME 11 SOLVED - TIER D+ CLEARED!]\n";
    std::cout << "  " << MakeFlag(courier, town, total) << "\n";
    std::cout << "********************************************************************\n";
    return 0;
}
