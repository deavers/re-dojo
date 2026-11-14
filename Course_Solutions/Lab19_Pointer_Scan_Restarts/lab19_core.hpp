// ============================================================================
// [Lab 19] Pointer Scan Across Restarts - world, path verification and flag (no I/O)
// ============================================================================
// Used by lab19_pointer_scan.cpp. Every build of the world uses a random heap layout (allocation
// order, sizes and junk allocations in between), so the hero's address changes every time. Only one
// path from the static object g_World survives a rebuild. Two decoys look right on screen: a mob
// whose gold mirrors the hero's every turn, and a snapshot copy of the hero refreshed every turn.
// Many more decoys are real paths to the hero's gold in the current run: the world's nearby list,
// its event log, the session's party and five of the session's six rosters hold the hero in new
// places after every rebuild (never where it was last time), so those paths work in one run only.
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

namespace lab19
{

constexpr std::uint32_t kKindHero = 1;
constexpr std::uint32_t kKindMob = 2;
constexpr std::uint32_t kEntityCount = 48;
constexpr std::size_t kHeroIndex = 37;  // the hero's index in the registry list
constexpr std::size_t kNearbySlots = 32;
constexpr std::size_t kPartySlots = 8;
constexpr std::size_t kRosterCount = 6;
constexpr std::size_t kRegistryRoster = 4; // rosters[4] is the registry; the other five are reshuffled
constexpr std::size_t kEventCount = 64;
constexpr std::size_t kEventFields = 2 * kEventCount; // source and target of every event
constexpr std::size_t kHeroEventFields = 12;          // event fields that name the hero in one build
constexpr std::size_t kMaxOffsets = 8;
constexpr int kRebuilds = 3;

struct Entity
{
    std::uint32_t id;            // +0x00
    std::uint32_t kind;          // +0x04
    float pos[3];                // +0x08
    std::int32_t hp;             // +0x14
    std::int32_t armor;          // +0x18
    char name[12];               // +0x1C
    std::uint32_t flags;         // +0x28
    std::int32_t skills[64];     // +0x2C
    std::int32_t gold;           // +0x12C
    std::int32_t inventory[52];  // +0x130
};

struct Registry
{
    std::uint32_t count;         // +0x00
    std::uint32_t capacity;      // +0x04
    std::uint64_t generation;    // +0x08
    std::uint64_t buckets[28];   // +0x10
    Entity** list;               // +0xF0  array of Entity* (8 bytes each)
};

struct Event
{
    Entity* source;              // +0x00
    Entity* target;              // +0x08
    std::uint32_t kind;          // +0x10
    std::int32_t amount;         // +0x14
};

struct EventLog
{
    std::uint32_t count;         // +0x00
    std::uint32_t head;          // +0x04
    Event entries[kEventCount];  // +0x08  decoy: the hero appears in new fields after every rebuild
};

struct Session
{
    std::uint64_t sessionId;          // +0x00
    std::uint64_t startTick;          // +0x08
    Entity* party[kPartySlots];       // +0x10  decoy: the hero sits in a new slot after every rebuild
    std::uint64_t counters[10];       // +0x50
    Registry* rosters[kRosterCount];  // +0xA0  rosters[4] at +0xC0 is the registry; the rest are decoys
    std::uint64_t reserved[6];        // +0xD0
};

struct World
{
    std::uint64_t frame;              // +0x00
    std::uint64_t seed;               // +0x08
    Entity* lastSpawned;              // +0x10  decoy: a mob whose gold mirrors the hero's every turn
    Entity* heroSnapshot;             // +0x18  decoy: a copy of the hero, refreshed every turn
    Entity* nearby[kNearbySlots];     // +0x20  decoy: the hero sits in a new slot after every rebuild
    EventLog* events;                 // +0x120 decoy: see EventLog
    std::uint64_t counters[200];      // +0x128
    Session* session;                 // +0x768
};

static_assert(sizeof(void*) == 8, "the reference offsets assume a 64-bit build");
static_assert(offsetof(Entity, gold) == 0x12C, "gold offset");
static_assert(sizeof(Entity) == 0x200, "Entity size");
static_assert(offsetof(Registry, list) == 0xF0, "list offset");
static_assert(sizeof(Event) == 0x18, "Event size");
static_assert(offsetof(EventLog, entries) == 0x08, "entries offset");
static_assert(offsetof(Session, party) == 0x10, "party offset");
static_assert(offsetof(Session, rosters) == 0xA0, "rosters offset");
static_assert(sizeof(Session) == 0x100, "Session size");
static_assert(offsetof(World, heroSnapshot) == 0x18, "snapshot offset");
static_assert(offsetof(World, nearby) == 0x20, "nearby offset");
static_assert(offsetof(World, events) == 0x120, "events offset");
static_assert(offsetof(World, session) == 0x768, "session offset");
static_assert(sizeof(World) == 0x770, "World size");

// Stable path: g_World +0x768 -> Session, +0xC0 (rosters[4]) -> Registry, +0xF0 -> list,
// +0x128 (= 37 * 8) -> hero, +0x12C = gold.

inline World g_World{};
inline std::vector<void*> g_Junk; // junk allocations that shift the heap layout (never freed)

// Where the hero was after the previous build (nothing yet): every decoy moves it somewhere else.
inline std::size_t g_PrevNearbySlot = kNearbySlots;
inline std::size_t g_PrevPartySlot = kPartySlots;
inline std::array<std::size_t, kRosterCount> g_PrevRosterIndex = {kEntityCount, kEntityCount, kEntityCount,
                                                                  kEntityCount, kEntityCount, kEntityCount};
inline std::array<bool, kEventFields> g_PrevEventHero = {};

// Small own PRNG (xorshift32): no dependence on a standard library's distributions.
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

inline Registry* RegistryRoster()
{
    return g_World.session->rosters[kRegistryRoster];
}

inline Entity* Hero()
{
    return RegistryRoster()->list[kHeroIndex];
}

// A random slot in [0, n) other than 'avoid'.
inline std::size_t SlotOtherThan(Rng& rng, std::size_t n, std::size_t avoid)
{
    std::size_t slot = rng.Next() % n;
    if (slot == avoid)
    {
        slot = (slot + 1 + rng.Next() % (n - 1)) % n;
    }
    return slot;
}

// Builds a fresh world (the previous one is simply abandoned - a "restart").
inline void BuildWorld(std::uint32_t seed)
{
    Rng rng{seed | 1u};
    const auto junk = [&rng]()
    {
        g_Junk.push_back(::operator new(16 + rng.Next() % 1024));
    };

    std::array<Entity*, kEntityCount> ents = {};
    std::array<std::uint32_t, kEntityCount> order = {};
    for (std::uint32_t i = 0; i < kEntityCount; ++i)
    {
        order[i] = i;
    }
    for (std::uint32_t i = kEntityCount - 1; i > 0; --i)
    {
        const std::uint32_t j = rng.Next() % (i + 1);
        const std::uint32_t t = order[i];
        order[i] = order[j];
        order[j] = t;
    }
    for (const std::uint32_t i : order)
    {
        junk();
        Entity* e = new Entity{};
        e->id = 900 + i;
        e->kind = (i == kHeroIndex) ? kKindHero : kKindMob;
        e->pos[0] = 1.0f * static_cast<float>(i);
        e->pos[2] = 2.0f;
        e->hp = 100;
        e->armor = 5;
        e->flags = 1;
        e->gold = 100;
        ents[i] = e;
    }
    const char heroName[] = "Wanderer";
    std::memcpy(ents[kHeroIndex]->name, heroName, sizeof(heroName));
    const auto randomMob = [&rng, &ents]()
    {
        std::uint32_t m = rng.Next() % (kEntityCount - 1);
        if (m >= kHeroIndex)
        {
            m += 1; // never the hero
        }
        return ents[m];
    };

    junk();
    Session* session = new Session{};
    session->sessionId = seed;
    for (std::size_t k = 0; k < kRosterCount; ++k)
    {
        junk();
        Registry* r = new Registry{};
        r->count = kEntityCount;
        r->capacity = kEntityCount + rng.Next() % 16;
        r->generation = k;
        junk();
        r->list = new Entity*[r->capacity]();
        if (k == kRegistryRoster)
        {
            for (std::uint32_t i = 0; i < kEntityCount; ++i)
            {
                r->list[i] = ents[i];
            }
        }
        else
        {
            // A reshuffled roster: all entities, the hero at an index other than last time.
            std::array<std::uint32_t, kEntityCount> sh = order;
            for (std::uint32_t i = kEntityCount - 1; i > 0; --i)
            {
                const std::uint32_t j = rng.Next() % (i + 1);
                const std::uint32_t t = sh[i];
                sh[i] = sh[j];
                sh[j] = t;
            }
            std::size_t at = 0;
            while (sh[at] != kHeroIndex)
            {
                ++at;
            }
            if (at == g_PrevRosterIndex[k])
            {
                const std::size_t other = (at + 1) % kEntityCount;
                sh[at] = sh[other];
                sh[other] = static_cast<std::uint32_t>(kHeroIndex);
                at = other;
            }
            for (std::uint32_t i = 0; i < kEntityCount; ++i)
            {
                r->list[i] = ents[sh[i]];
            }
            g_PrevRosterIndex[k] = at;
        }
        session->rosters[k] = r;
    }

    const std::size_t partySlot = SlotOtherThan(rng, kPartySlots, g_PrevPartySlot);
    for (std::size_t i = 0; i < kPartySlots; ++i)
    {
        session->party[i] = (i == partySlot) ? ents[kHeroIndex] : randomMob();
    }
    g_PrevPartySlot = partySlot;

    junk();
    EventLog* log = new EventLog{};
    log->count = static_cast<std::uint32_t>(kEventCount);
    std::array<bool, kEventFields> heroField = {};
    std::size_t placed = 0;
    while (placed < kHeroEventFields)
    {
        const std::size_t f = rng.Next() % kEventFields;
        if (!heroField[f] && !g_PrevEventHero[f])
        {
            heroField[f] = true;
            ++placed;
        }
    }
    for (std::size_t i = 0; i < kEventCount; ++i)
    {
        log->entries[i].source = heroField[2 * i] ? ents[kHeroIndex] : randomMob();
        log->entries[i].target = heroField[2 * i + 1] ? ents[kHeroIndex] : randomMob();
        log->entries[i].kind = rng.Next() % 4;
        log->entries[i].amount = static_cast<std::int32_t>(rng.Next() % 50);
    }
    g_PrevEventHero = heroField;

    g_World.frame = 0;
    g_World.seed = seed;
    g_World.session = session;
    g_World.events = log;
    g_World.lastSpawned = randomMob();
    g_World.heroSnapshot = new Entity(*ents[kHeroIndex]);

    const std::size_t nearbySlot = SlotOtherThan(rng, kNearbySlots, g_PrevNearbySlot);
    for (std::size_t i = 0; i < kNearbySlots; ++i)
    {
        g_World.nearby[i] = (i == nearbySlot) ? ents[kHeroIndex] : randomMob();
    }
    g_PrevNearbySlot = nearbySlot;
}

// One game turn: both decoys follow the hero, so on screen they look exactly like it.
inline void Turn()
{
    *g_World.heroSnapshot = *Hero();
    g_World.lastSpawned->gold = Hero()->gold;
    g_World.frame += 1;
}

struct Region
{
    const unsigned char* begin;
    std::size_t size;
};

inline std::vector<Region> WorldRegions()
{
    std::vector<Region> r;
    const auto add = [&r](const void* p, std::size_t n)
    {
        r.push_back({static_cast<const unsigned char*>(p), n});
    };
    add(&g_World, sizeof(g_World));
    add(g_World.session, sizeof(Session));
    add(g_World.events, sizeof(EventLog));
    for (const Registry* reg : g_World.session->rosters)
    {
        add(reg, sizeof(Registry));
        add(reg->list, sizeof(Entity*) * reg->capacity);
    }
    for (std::uint32_t i = 0; i < kEntityCount; ++i)
    {
        add(RegistryRoster()->list[i], sizeof(Entity));
    }
    add(g_World.heroSnapshot, sizeof(Entity));
    return r;
}

inline bool Inside(const std::vector<Region>& regions, std::uintptr_t addr, std::size_t len)
{
    for (const Region& rg : regions)
    {
        const auto lo = reinterpret_cast<std::uintptr_t>(rg.begin);
        if (addr >= lo && len <= rg.size && addr - lo <= rg.size - len)
        {
            return true;
        }
    }
    return false;
}

// Follows the path from g_World in the CURRENT world; every read is bounds-checked.
inline bool ResolvesToHeroGold(const std::vector<std::size_t>& offsets)
{
    if (offsets.empty() || offsets.size() > kMaxOffsets)
    {
        return false;
    }
    const std::vector<Region> regions = WorldRegions();
    std::uintptr_t cur = reinterpret_cast<std::uintptr_t>(&g_World);
    for (std::size_t i = 0; i + 1 < offsets.size(); ++i)
    {
        const std::uintptr_t slot = cur + offsets[i];
        if (!Inside(regions, slot, sizeof(void*)))
        {
            return false;
        }
        std::uintptr_t next = 0;
        std::memcpy(&next, reinterpret_cast<const void*>(slot), sizeof(next));
        if (next == 0)
        {
            return false;
        }
        cur = next;
    }
    return cur + offsets.back() == reinterpret_cast<std::uintptr_t>(&Hero()->gold);
}

// The path must reach the hero's gold in kRebuilds freshly built worlds.
inline bool VerifyAcrossRebuilds(const std::vector<std::size_t>& offsets, std::uint32_t seedBase)
{
    for (int k = 0; k < kRebuilds; ++k)
    {
        BuildWorld(seedBase + 0x9E3779B9u * static_cast<std::uint32_t>(k + 1));
        if (!ResolvesToHeroGold(offsets))
        {
            return false;
        }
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

// The flag mixes a neutral tag with the submitted path (lower-case hex, comma separated).
inline std::string MakeFlag(const std::vector<std::size_t>& offsets)
{
    std::ostringstream path;
    for (std::size_t i = 0; i < offsets.size(); ++i)
    {
        path << (i ? "," : "") << std::hex << offsets[i];
    }
    std::ostringstream out;
    out << "FLAG{LAB19_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0')
        << Fnv1a64("lab19|" + path.str()) << "}";
    return out.str();
}

} // namespace lab19
