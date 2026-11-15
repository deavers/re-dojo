// ============================================================================
// [Lab 23] The Long Caravan - linked list of wagons, win check and flag (no I/O)
// ============================================================================
// Shared by lab23_linked_list.cpp (the target) and check/lab23_selftest.cpp (CTest).
// The caravan is a doubly linked list on the heap, allocated in a random order with junk in between, so the
// wagons sit at new, unordered addresses on every start. The guild keeps a pool of 31 spare wagons with the same
// name, flags, weight and old next / prev pointers as the strongbox, outside the list. Ids are drawn from one
// shuffled range (kBaseId ..) for all wagons, spares included, so neither the order of ids nor a gap in them marks
// the strongbox, and the total load on screen minus the other wagons' weights fits all 32 wagons a scan for the name
// finds. The walk along the list tells which one travels; so does the win check's snapshot g_Start, which keeps raw
// pointers to the wagons in the order they set off (a known exception, guide section 6).
// ============================================================================
#pragma once

#include <array>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <sstream>
#include <string>
#include <vector>

namespace lab23
{

constexpr std::uint32_t kFlagAttached = 0x01;

struct Wagon
{
    std::uint32_t id;          // +0x00
    std::uint32_t flags;       // +0x04
    Wagon* next;               // +0x08
    Wagon* prev;               // +0x10
    char name[16];             // +0x18
    std::uint32_t gold;        // +0x28
    std::uint32_t weight;      // +0x2C
    std::uint64_t reserved[2]; // +0x30
};

struct Caravan
{
    std::uint64_t day;         // +0x00
    Wagon* head;               // +0x08
    Wagon* tail;               // +0x10
    Wagon** pool;              // +0x18  spare wagons kept for reuse (outside the list)
    std::uint32_t count;       // +0x20
    std::uint32_t poolCount;   // +0x24
};

static_assert(sizeof(void*) == 8, "the reference offsets assume a 64-bit build");
static_assert(offsetof(Wagon, next) == 0x08 && offsetof(Wagon, prev) == 0x10, "links");
static_assert(offsetof(Wagon, gold) == 0x28 && sizeof(Wagon) == 0x40, "Wagon layout");
static_assert(offsetof(Caravan, head) == 0x08 && offsetof(Caravan, pool) == 0x18, "Caravan layout");

constexpr std::size_t kWagons = 6;
constexpr std::size_t kStrongbox = 3; // fourth wagon from the head
constexpr std::array<const char*, kWagons> kNames = {"Lead", "Grain", "Cloth", "Strongbox", "Spice", "Rear"};
constexpr std::size_t kSpares = 31;
constexpr std::uint32_t kBaseId = 400;
constexpr std::uint32_t kGoldGoal = 7777;

inline Caravan g_Caravan{};
inline std::vector<void*> g_Junk;

// What the caravan looked like when it set off - kept outside the caravan, for the win check.
struct Snapshot
{
    std::array<Wagon*, kWagons> order{};
    std::array<std::uint32_t, kWagons> gold{};
    std::array<Wagon*, kSpares> spares{};
    std::array<std::uint32_t, kSpares> spareGold{};
};
inline Snapshot g_Start{};

struct Rng
{
    std::uint32_t s;
    std::uint32_t Next()
    {
        s ^= s << 13;
        s ^= s >> 17;
        s ^= s << 5;
        return s;
    }
};

inline void Build(std::uint32_t seed)
{
    Rng rng{seed | 1u};
    constexpr std::size_t kAll = kWagons + kSpares;
    std::array<std::size_t, kAll> order{};
    for (std::size_t i = 0; i < kAll; ++i)
    {
        order[i] = i; // indexes from kWagons on are spares
    }
    for (std::size_t i = kAll - 1; i > 0; --i)
    {
        const std::size_t j = rng.Next() % (i + 1);
        const std::size_t t = order[i];
        order[i] = order[j];
        order[j] = t;
    }
    std::array<std::uint32_t, kAll> ids{}; // one id range for the caravan and the spares, in a random order
    for (std::size_t i = 0; i < kAll; ++i)
    {
        ids[i] = kBaseId + static_cast<std::uint32_t>(i);
    }
    for (std::size_t i = kAll - 1; i > 0; --i)
    {
        const std::size_t j = rng.Next() % (i + 1);
        const std::uint32_t t = ids[i];
        ids[i] = ids[j];
        ids[j] = t;
    }
    std::array<Wagon*, kAll> w{};
    for (const std::size_t i : order)
    {
        g_Junk.push_back(::operator new(16 + rng.Next() % 512));
        w[i] = new Wagon{};
        w[i]->id = ids[i];
        const char* name = (i >= kWagons) ? kNames[kStrongbox] : kNames[i];
        std::memcpy(w[i]->name, name, std::strlen(name));
        w[i]->gold = 70000 + rng.Next() % 800000; // always above 0xFFFF
        w[i]->weight = 200 + rng.Next() % 600;
    }
    for (std::size_t i = 0; i < kWagons; ++i)
    {
        w[i]->flags = kFlagAttached;
        w[i]->next = (i + 1 < kWagons) ? w[i + 1] : nullptr;
        w[i]->prev = (i > 0) ? w[i - 1] : nullptr;
        g_Start.order[i] = w[i];
        g_Start.gold[i] = w[i]->gold;
    }
    Wagon** pool = new Wagon*[kSpares];
    for (std::size_t k = 0; k < kSpares; ++k)
    {
        Wagon* spare = w[kWagons + k];
        spare->flags = kFlagAttached;    // stale: left over from when it travelled
        spare->weight = w[kStrongbox]->weight; // the load on screen does not single out the strongbox either
        spare->next = w[kStrongbox + 1]; // old links still set
        spare->prev = w[kStrongbox - 1];
        pool[k] = spare;
        g_Start.spares[k] = spare;
        g_Start.spareGold[k] = spare->gold;
    }
    g_Caravan = Caravan{};
    g_Caravan.head = w[0];
    g_Caravan.tail = w[kWagons - 1];
    g_Caravan.pool = pool;
    g_Caravan.count = static_cast<std::uint32_t>(kWagons);
    g_Caravan.poolCount = static_cast<std::uint32_t>(kSpares);
}

inline std::uint32_t TotalWeight()
{
    std::uint32_t sum = 0;
    for (const Wagon* p = g_Caravan.head; p != nullptr; p = p->next)
    {
        sum += p->weight;
    }
    return sum;
}

// The live strongbox gets exactly the goal; the list, every other wagon and every spare stay as they were.
inline bool CheckWin()
{
    if (g_Caravan.head != g_Start.order[0] || g_Caravan.tail != g_Start.order[kWagons - 1] ||
        g_Caravan.count != kWagons)
    {
        return false;
    }
    for (std::size_t k = 0; k < kSpares; ++k)
    {
        if (g_Start.spares[k]->gold != g_Start.spareGold[k])
        {
            return false;
        }
    }
    const Wagon* p = g_Caravan.head;
    for (std::size_t i = 0; i < kWagons; ++i, p = p->next)
    {
        if (p != g_Start.order[i] || (i > 0 && p->prev != g_Start.order[i - 1]))
        {
            return false;
        }
        const std::uint32_t want = (i == kStrongbox) ? kGoldGoal : g_Start.gold[i];
        if (p->gold != want)
        {
            return false;
        }
    }
    return p == nullptr;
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

// The flag mixes a neutral tag with the strongbox's place in the caravan (as a number from kBaseId) and its gold,
// read from the list. The id itself changes from run to run, the flag does not.
inline std::string MakeFlag()
{
    const Wagon* box = g_Start.order[kStrongbox];
    const std::string seal = "lab23|" + std::to_string(kBaseId + static_cast<std::uint32_t>(kStrongbox)) + "|" +
                             std::to_string(box->gold);
    std::ostringstream out;
    out << "FLAG{LAB23_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab23
