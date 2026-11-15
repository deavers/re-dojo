// ============================================================================
// [Lab 36] The Hall of Crowns - .pak archive format, loader, win check and flag (no I/O)
// ============================================================================
// Shared by lab36_pak_archive.cpp (the game) and check/lab36_selftest.cpp (the archive checker).
//
// Archive, version 2, little-endian:
//   header (0x10 bytes)
//     +0x00 char[4] magic "DPAK"
//     +0x04 u16     version (2)
//     +0x06 u16     entry count (5)
//     +0x08 u32     offset of the table of contents (TOC) from the start of the file
//     +0x0C u32     install id: an archive only loads in the run that installed it
//   entry data: each entry XOR-ed with its own keystream (see EntryKeystream), anywhere in the file
//   TOC: one 0x20-byte record per entry
//     +0x00 char[20] name, zero-padded
//     +0x14 u32      offset of the entry's data
//     +0x18 u32      size of the entry's data
//     +0x1C u32      FNV-1a 32 of the entry's plain (decoded) data
// The loader accepts an entry anywhere in the file as long as it lies outside the header and the TOC.
// ============================================================================
#pragma once

#include <array>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <map>
#include <sstream>
#include <string>
#include <vector>

namespace lab36
{

constexpr char kMagic[4] = {'D', 'P', 'A', 'K'};
constexpr std::uint16_t kVersion = 2;
constexpr std::size_t kHeaderSize = 0x10;
constexpr std::size_t kTocRecord = 0x20;
constexpr std::size_t kNameLen = 20;
constexpr std::size_t kEntryCount = 5;
constexpr std::size_t kMaxArchive = 4096;

struct Entry
{
    const char* name;
    const char* data;
};

// The data the game ships. Index 2 is the settings file the legend is about.
inline constexpr char kReadme[] = "Welcome to the Hall of Crowns.\n";
inline constexpr char kItems[] = "id,name,price\n1,torch,5\n2,rope,8\n3,crown,9000\n";
inline constexpr char kSettingsIni[] = "difficulty=normal\nhardcore=0\nlanguage=en\n";
inline constexpr char kQuests[] = "1 Light the torches\n2 Climb the tower\n3 Claim the crown\n";
inline constexpr char kCredits[] = "Made for RE:DOJO practice.\n";
constexpr std::array<Entry, kEntryCount> kShipped = {{
    {"readme.txt", kReadme},
    {"items.csv", kItems},
    {"settings.ini", kSettingsIni},
    {"quests.txt", kQuests},
    {"credits.txt", kCredits},
}};
constexpr std::size_t kSettings = 2;

// The legend: these four settings and nothing else, in any order, one "key=value\n" line each.
inline const std::map<std::string, std::string> kLegend = {
    {"difficulty", "legend"}, {"hardcore", "1"}, {"language", "en"}, {"devmenu", "1"}};

inline std::uint32_t Fnv1a32(const unsigned char* p, std::size_t n)
{
    std::uint32_t h = 0x811C9DC5u;
    for (std::size_t i = 0; i < n; ++i)
    {
        h ^= p[i];
        h *= 0x01000193u;
    }
    return h;
}

inline std::uint32_t Fnv1a32(const std::string& s)
{
    return Fnv1a32(reinterpret_cast<const unsigned char*>(s.data()), s.size());
}

// Keystream of one entry: xorshift32 seeded with FNV-1a 32 of the name XOR the install id, byte = bits 16..23.
inline void Crypt(std::string& data, const std::string& name, std::uint32_t install)
{
    std::uint32_t s = Fnv1a32(name) ^ install;
    if (s == 0)
    {
        s = 1;
    }
    for (char& c : data)
    {
        s ^= s << 13;
        s ^= s >> 17;
        s ^= s << 5;
        c = static_cast<char>(static_cast<unsigned char>(c) ^ static_cast<unsigned char>(s >> 16));
    }
}

template <typename T>
inline void Put(std::vector<unsigned char>& f, std::size_t at, T v)
{
    std::memcpy(f.data() + at, &v, sizeof(T));
}

template <typename T>
inline T Get(const std::vector<unsigned char>& f, std::size_t at)
{
    T v{};
    std::memcpy(&v, f.data() + at, sizeof(T));
    return v;
}

// The archive as the installer writes it: header, entry data in order, TOC at the end. 'packedSettings' (optional)
// receives the settings text exactly as it was packed (the installer remembers what it wrote).
// Every file is packed with the size it had when the game was built: the sizes are constants in the installer's
// code, not read from the text in memory. The sizes belong to the slots of kShipped, not to the names: in its own
// slot settings.ini is always packed with the shipped 41 bytes, whatever the text in memory says, so a legend
// (51 bytes) needs a grown entry. Swapping the name pointers in kShipped puts the settings name on a longer slot
// and the installer packs more bytes under it; turning that into the legend still takes the TOC and a grown,
// appended record (a known exception, guide section 6).
inline std::vector<unsigned char> BuildShipped(std::uint32_t install, std::string* packedSettings = nullptr)
{
    std::vector<unsigned char> f(kHeaderSize, 0);
    std::memcpy(f.data(), kMagic, sizeof(kMagic));
    Put<std::uint16_t>(f, 0x04, kVersion);
    Put<std::uint16_t>(f, 0x06, static_cast<std::uint16_t>(kEntryCount));
    Put<std::uint32_t>(f, 0x0C, install);
    std::array<std::uint32_t, kEntryCount> offsets{};
    std::array<std::uint32_t, kEntryCount> sizes{};
    std::array<std::uint32_t, kEntryCount> sums{};
    const auto pack = [&](std::size_t i, std::size_t size)
    {
        std::string d(kShipped[i].data, size);
        if (i == kSettings && packedSettings != nullptr)
        {
            *packedSettings = d;
        }
        sizes[i] = static_cast<std::uint32_t>(size);
        sums[i] = Fnv1a32(d);
        Crypt(d, kShipped[i].name, install);
        offsets[i] = static_cast<std::uint32_t>(f.size());
        f.insert(f.end(), d.begin(), d.end());
    };
    pack(0, sizeof(kReadme) - 1);
    pack(1, sizeof(kItems) - 1);
    pack(2, sizeof(kSettingsIni) - 1);
    pack(3, sizeof(kQuests) - 1);
    pack(4, sizeof(kCredits) - 1);
    const std::size_t toc = f.size();
    Put<std::uint32_t>(f, 0x08, static_cast<std::uint32_t>(toc));
    f.resize(toc + kEntryCount * kTocRecord, 0);
    for (std::size_t i = 0; i < kEntryCount; ++i)
    {
        const std::size_t r = toc + i * kTocRecord;
        std::memcpy(f.data() + r, kShipped[i].name, std::strlen(kShipped[i].name));
        Put<std::uint32_t>(f, r + 0x14, offsets[i]);
        Put<std::uint32_t>(f, r + 0x18, sizes[i]);
        Put<std::uint32_t>(f, r + 0x1C, sums[i]);
    }
    return f;
}

// Loads an archive installed in run 'install'; out[i] is the plain data of kShipped[i].name.
// Every failure is reported the same way (no hint which check failed).
inline bool Load(const std::vector<unsigned char>& f, std::uint32_t install, std::array<std::string, kEntryCount>& out)
{
    if (f.size() < kHeaderSize || f.size() > kMaxArchive || std::memcmp(f.data(), kMagic, sizeof(kMagic)) != 0 ||
        Get<std::uint16_t>(f, 0x04) != kVersion || Get<std::uint16_t>(f, 0x06) != kEntryCount ||
        Get<std::uint32_t>(f, 0x0C) != install)
    {
        return false;
    }
    const std::size_t toc = Get<std::uint32_t>(f, 0x08);
    const std::size_t tocEnd = toc + kEntryCount * kTocRecord;
    if (toc < kHeaderSize || tocEnd > f.size())
    {
        return false;
    }
    std::array<bool, kEntryCount> seen{};
    for (std::size_t i = 0; i < kEntryCount; ++i)
    {
        const std::size_t r = toc + i * kTocRecord;
        char nameBuf[kNameLen + 1] = {};
        std::memcpy(nameBuf, f.data() + r, kNameLen);
        const std::string name(nameBuf);
        std::size_t which = kEntryCount;
        for (std::size_t k = 0; k < kEntryCount; ++k)
        {
            if (name == kShipped[k].name)
            {
                which = k;
            }
        }
        if (which == kEntryCount || seen[which])
        {
            return false;
        }
        seen[which] = true;
        const std::size_t off = Get<std::uint32_t>(f, r + 0x14);
        const std::size_t size = Get<std::uint32_t>(f, r + 0x18);
        if (off < kHeaderSize || size > f.size() || off > f.size() - size || (off < tocEnd && off + size > toc))
        {
            return false;
        }
        std::string d(reinterpret_cast<const char*>(f.data() + off), size);
        Crypt(d, name, install);
        if (Fnv1a32(d) != Get<std::uint32_t>(f, r + 0x1C))
        {
            return false;
        }
        out[which] = d;
    }
    return true;
}

// Parses "key=value\n" lines; false for a malformed line or a repeated key.
inline bool ParseSettings(const std::string& text, std::map<std::string, std::string>& out)
{
    std::size_t at = 0;
    while (at < text.size())
    {
        const std::size_t nl = text.find('\n', at);
        if (nl == std::string::npos)
        {
            return false;
        }
        const std::string line = text.substr(at, nl - at);
        const std::size_t eq = line.find('=');
        if (eq == std::string::npos || eq == 0 || !out.emplace(line.substr(0, eq), line.substr(eq + 1)).second)
        {
            return false;
        }
        at = nl + 1;
    }
    return true;
}

inline std::uint64_t Fnv1a64(const std::string& text)
{
    std::uint64_t h = 0xCBF29CE484222325ULL;
    for (const unsigned char c : text)
    {
        h ^= c;
        h *= 0x100000001B3ULL;
    }
    return h;
}

// What Install remembers about each archive it writes in this run: a keyed hash of the settings it packed, taken
// over the parsed settings sorted by key (raw text if it does not parse). The same settings in another line order
// (known plaintext of a game-packed entry lets lines be swapped by XOR) give the same mark.
inline std::uint64_t InstalledMark(std::uint32_t install, const std::string& settings)
{
    std::map<std::string, std::string> parsed;
    std::string canonical;
    if (ParseSettings(settings, parsed))
    {
        for (const auto& [k, v] : parsed)
        {
            canonical += k + "=" + v + "\n";
        }
    }
    else
    {
        canonical = "raw|" + settings;
    }
    return Fnv1a64("installed|" + std::to_string(install) + "|" + canonical);
}

// 'installed' holds InstalledMark of every settings text Install wrote in this run. The settings must come from
// an edited archive, not from one the game packed itself (e.g. after the settings literal was changed in memory).
inline bool CheckWin(const std::array<std::string, kEntryCount>& data, std::uint32_t install,
                     const std::vector<std::uint64_t>& installed)
{
    for (std::size_t i = 0; i < kEntryCount; ++i)
    {
        if (i != kSettings && data[i] != kShipped[i].data)
        {
            return false; // every other file must stay exactly as shipped
        }
    }
    const std::uint64_t mark = InstalledMark(install, data[kSettings]);
    for (const std::uint64_t m : installed)
    {
        if (m == mark)
        {
            return false; // these settings are exactly what the installer itself wrote
        }
    }
    std::map<std::string, std::string> settings;
    return ParseSettings(data[kSettings], settings) && settings == kLegend;
}

// The flag mixes a neutral tag, the install id and the loaded settings (sorted by key).
inline std::string MakeFlag(std::uint32_t install, const std::array<std::string, kEntryCount>& data)
{
    std::map<std::string, std::string> settings;
    ParseSettings(data[kSettings], settings);
    std::string seal = "lab36|" + std::to_string(install);
    for (const auto& [k, v] : settings)
    {
        seal += "|" + k + "=" + v;
    }
    std::ostringstream out;
    out << "FLAG{LAB36_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab36
