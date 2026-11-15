// ============================================================================
// [Lab 21] Two Builds, One Signature - code images, pattern check and flag (no I/O)
// ============================================================================
// Shared by lab21_stable_aob.cpp. The game keeps the code of two builds of itself in memory (1.0 and 1.1, built with
// different optimisation settings: the ammo field moved, the prologue and a jump distance changed). Each image holds
// three functions of the same shape:
//   ReduceAmmo    mov eax, [rcx+ammo]; sub eax, edx; mov [rcx+ammo], eax; test eax, eax; jns; clamp to 0
//   ReduceHealth  the same with the health field, but jg instead of jns
//   AddScore      the same with the score field, but add eax, edx instead of sub
// The injection point is "mov [rcx+ammo], eax" in ReduceAmmo (89 81 + disp32). A signature passes when it matches
// exactly once in each image and match + offset lands on the injection point in both.
// One signature that holds: 2B C2 89 81 ?? 01 00 00 85 C0 79 ?? +2 (only the ammo store has sub 2B C2 before it
// and test / jns 85 C0 79 after it; health has jg 7F, score has add 03 C2).
// ============================================================================
#pragma once

#include <cctype>
#include <cstddef>
#include <cstdint>
#include <iomanip>
#include <sstream>
#include <string>
#include <vector>

namespace lab21
{

// Build 1.0: ammo at +0x11C, health at +0x118, score at +0x130; ReduceAmmo saves rbx.
constexpr unsigned char kBuild10[] = {
    // AddScore
    0x8B, 0x81, 0x30, 0x01, 0x00, 0x00,       // mov eax, [rcx+0x130]
    0x03, 0xC2,                               // add eax, edx
    0x89, 0x81, 0x30, 0x01, 0x00, 0x00,       // mov [rcx+0x130], eax
    0x85, 0xC0, 0x79, 0x0A,                   // test eax, eax; jns +0x0A
    0xC7, 0x81, 0x30, 0x01, 0x00, 0x00, 0xFF, 0xFF, 0xFF, 0x7F, // mov dword [rcx+0x130], 0x7FFFFFFF
    0xC3, 0xCC, 0xCC, 0xCC,
    // ReduceAmmo (+0x20)
    0x48, 0x89, 0x5C, 0x24, 0x08,             // mov [rsp+8], rbx
    0x8B, 0x81, 0x1C, 0x01, 0x00, 0x00,       // mov eax, [rcx+0x11C]
    0x2B, 0xC2,                               // sub eax, edx
    0x89, 0x81, 0x1C, 0x01, 0x00, 0x00,       // mov [rcx+0x11C], eax   <- injection point (+0x2D)
    0x85, 0xC0, 0x79, 0x0A,                   // test eax, eax; jns +0x0A
    0xC7, 0x81, 0x1C, 0x01, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, // mov dword [rcx+0x11C], 0
    0x48, 0x8B, 0x5C, 0x24, 0x08,             // mov rbx, [rsp+8]
    0xC3, 0xCC, 0xCC,
    // ReduceHealth (+0x49)
    0x8B, 0x81, 0x18, 0x01, 0x00, 0x00,       // mov eax, [rcx+0x118]
    0x2B, 0xC2,                               // sub eax, edx
    0x89, 0x81, 0x18, 0x01, 0x00, 0x00,       // mov [rcx+0x118], eax
    0x85, 0xC0, 0x7F, 0x0A,                   // test eax, eax; jg +0x0A
    0xC7, 0x81, 0x18, 0x01, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, // mov dword [rcx+0x118], 0
    0xC3, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC,
    0xCC, 0xCC,
};

// Build 1.1: ammo at +0x124, health at +0x120, score at +0x138; no rbx save, longer clamp jump.
constexpr unsigned char kBuild11[] = {
    // ReduceHealth
    0x8B, 0x81, 0x20, 0x01, 0x00, 0x00,       // mov eax, [rcx+0x120]
    0x2B, 0xC2,                               // sub eax, edx
    0x89, 0x81, 0x20, 0x01, 0x00, 0x00,       // mov [rcx+0x120], eax
    0x85, 0xC0, 0x7F, 0x0B,                   // test eax, eax; jg +0x0B
    0xC7, 0x81, 0x20, 0x01, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, // mov dword [rcx+0x120], 0
    0x90, 0xC3, 0xCC, 0xCC,
    // AddScore (+0x20)
    0x8B, 0x81, 0x38, 0x01, 0x00, 0x00,       // mov eax, [rcx+0x138]
    0x03, 0xC2,                               // add eax, edx
    0x89, 0x81, 0x38, 0x01, 0x00, 0x00,       // mov [rcx+0x138], eax
    0x85, 0xC0, 0x79, 0x0B,                   // test eax, eax; jns +0x0B
    0xC7, 0x81, 0x38, 0x01, 0x00, 0x00, 0xFF, 0xFF, 0xFF, 0x7F, // mov dword [rcx+0x138], 0x7FFFFFFF
    0x90, 0xC3, 0xCC, 0xCC,
    // ReduceAmmo (+0x40)
    0x8B, 0x81, 0x24, 0x01, 0x00, 0x00,       // mov eax, [rcx+0x124]
    0x2B, 0xC2,                               // sub eax, edx
    0x89, 0x81, 0x24, 0x01, 0x00, 0x00,       // mov [rcx+0x124], eax   <- injection point (+0x48)
    0x85, 0xC0, 0x79, 0x0B,                   // test eax, eax; jns +0x0B
    0xC7, 0x81, 0x24, 0x01, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, // mov dword [rcx+0x124], 0
    0x90, 0xC3, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC, 0xCC,
    0xCC, 0xCC,
};

constexpr std::size_t kInject10 = 0x2D;
constexpr std::size_t kInject11 = 0x48;
static_assert(kBuild10[kInject10] == 0x89 && kBuild10[kInject10 + 2] == 0x1C, "1.0 injection point");
static_assert(kBuild11[kInject11] == 0x89 && kBuild11[kInject11 + 2] == 0x24, "1.1 injection point");

constexpr std::size_t kMinTokens = 6;
constexpr std::size_t kMaxTokens = 64;

struct Pattern
{
    std::vector<int> bytes; // -1 = wildcard
    long long offset = 0;   // injection point = match + offset
};

// "8B 81 ?? 01 00 00 +2": hex bytes or ?? (a single ? too), optionally a last token +N / -N (decimal or 0x hex).
inline bool Parse(const std::string& line, Pattern& out)
{
    std::istringstream in(line);
    std::string tok;
    out = Pattern{};
    bool haveOffset = false;
    while (in >> tok)
    {
        if (haveOffset)
        {
            return false; // nothing may follow the offset
        }
        if (tok[0] == '+' || tok[0] == '-')
        {
            try
            {
                std::size_t used = 0;
                const long long v = std::stoll(tok.substr(1), &used, 0);
                if (used != tok.size() - 1 || v > 0x1000)
                {
                    return false;
                }
                out.offset = (tok[0] == '-') ? -v : v;
            }
            catch (const std::exception&)
            {
                return false;
            }
            haveOffset = true;
            continue;
        }
        if (tok == "??" || tok == "?")
        {
            out.bytes.push_back(-1);
            continue;
        }
        if (tok.size() != 2 || !std::isxdigit(static_cast<unsigned char>(tok[0])) ||
            !std::isxdigit(static_cast<unsigned char>(tok[1])))
        {
            return false;
        }
        out.bytes.push_back(static_cast<int>(std::stoul(tok, nullptr, 16)));
    }
    return out.bytes.size() >= kMinTokens && out.bytes.size() <= kMaxTokens;
}

template <std::size_t N>
inline std::vector<std::size_t> Scan(const unsigned char (&image)[N], const Pattern& p)
{
    std::vector<std::size_t> hits;
    for (std::size_t at = 0; at + p.bytes.size() <= N; ++at)
    {
        bool ok = true;
        for (std::size_t i = 0; i < p.bytes.size() && ok; ++i)
        {
            ok = p.bytes[i] < 0 || image[at + i] == p.bytes[i];
        }
        if (ok)
        {
            hits.push_back(at);
        }
    }
    return hits;
}

// Exactly one match in each build, and match + offset is the injection point in both.
inline bool Check(const Pattern& p)
{
    const std::vector<std::size_t> a = Scan(kBuild10, p);
    const std::vector<std::size_t> b = Scan(kBuild11, p);
    return a.size() == 1 && b.size() == 1 && static_cast<long long>(a[0]) + p.offset == static_cast<long long>(kInject10) &&
           static_cast<long long>(b[0]) + p.offset == static_cast<long long>(kInject11);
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

// The flag mixes a neutral tag with where the signature lands in both builds (the same for every right signature).
inline std::string MakeFlag(const Pattern& p)
{
    const std::size_t a = Scan(kBuild10, p)[0], b = Scan(kBuild11, p)[0];
    const std::string seal = "lab21|" + std::to_string(a + static_cast<std::size_t>(p.offset)) + "|" +
                             std::to_string(b + static_cast<std::size_t>(p.offset));
    std::ostringstream out;
    out << "FLAG{LAB21_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab21
