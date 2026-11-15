// ============================================================================
// [Lab 25] The Sky Ledge - runner physics, win check and flag (no I/O)
// ============================================================================
// Shared by lab25_physics.cpp (the target) and check/lab25_selftest.cpp (CTest).
// The runner moves right at a constant speed; one tick = 0.02 s, semi-implicit Euler:
//   vel.y -= gravity * dt;  pos += vel * dt.
// The ledge is the top of a pillar at height 12 between x = 40 and x = 44; landing needs a fall onto it from
// above. The track ends at x = 60. x = 42 (the middle of the pillar) comes 10.5 s after a standing jump; with a
// 6 m/s jump a gravity of 0.925 lands there (anything from about 0.893 to 0.96 does). The position is the game's
// own: it is checked against a copy kept outside the runner on every tick, so writing it ("teleporting") spoils
// the run. Gravity and jump speed differ a little on every start. The screen shows a display cache (speed in km/h,
// height in whole metres), not the physics fields.
// ============================================================================
#pragma once

#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <sstream>
#include <string>

namespace lab25
{

struct Vec3
{
    float x, y, z;
};

struct Runner
{
    Vec3 pos;               // +0x00
    Vec3 vel;               // +0x0C
    float gravity;          // +0x18  m/s^2, pulls down
    float jumpSpeed;        // +0x1C  vertical speed a jump starts with
    std::uint32_t grounded; // +0x20
    std::uint32_t landedOn; // +0x24  0 nothing yet, 1 ground, 2 ledge (display)
    float hudSpeedKmh;      // +0x28  display cache
    std::int32_t hudHeightM; // +0x2C display cache
};

static_assert(offsetof(Runner, vel) == 0x0C && offsetof(Runner, gravity) == 0x18, "Runner layout");
static_assert(offsetof(Runner, jumpSpeed) == 0x1C && offsetof(Runner, hudSpeedKmh) == 0x28, "Runner layout");
static_assert(sizeof(Runner) == 0x30, "Runner size");

constexpr float kDt = 0.02f;
constexpr float kRunSpeed = 4.0f;
constexpr float kLedgeTop = 12.0f;
constexpr float kLedgeFrom = 40.0f;
constexpr float kLedgeTo = 44.0f;
constexpr float kTrackEnd = 60.0f;
constexpr int kTicksPerSecond = 50;

inline Runner g_Runner{};

// Kept outside the runner (the truth for the win check).
struct Truth
{
    Vec3 pos{};
    bool teleported = false;
    bool onLedge = false;
    bool finished = false;
};
inline Truth g_Truth{};

inline void RefreshHud(Runner& r)
{
    const float speed = std::sqrt(r.vel.x * r.vel.x + r.vel.y * r.vel.y);
    r.hudSpeedKmh = std::round(speed * 3.6f);
    r.hudHeightM = static_cast<std::int32_t>(r.pos.y);
}

// seed: gravity in [9.5, 10.1) and jump speed in [5.5, 6.5) for this start.
inline void Reset(Runner& r, std::uint32_t seed)
{
    std::uint32_t s = seed | 1u;
    s ^= s << 13;
    s ^= s >> 17;
    s ^= s << 5;
    r = Runner{};
    r.vel.x = kRunSpeed;
    r.gravity = 9.5f + 0.6f * static_cast<float>(s & 0xFFFFu) / 65536.0f;
    r.jumpSpeed = 5.5f + static_cast<float>((s >> 16) & 0xFFFFu) / 65536.0f;
    r.grounded = 1;
    g_Truth = Truth{};
    g_Truth.pos = r.pos;
    RefreshHud(r);
}

inline void Jump(Runner& r)
{
    if (r.grounded != 0 && !g_Truth.finished)
    {
        r.vel.y = r.jumpSpeed;
        r.grounded = 0;
    }
}

inline void Tick(Runner& r)
{
    if (g_Truth.finished)
    {
        return;
    }
    if (std::memcmp(&r.pos, &g_Truth.pos, sizeof(Vec3)) != 0)
    {
        g_Truth.teleported = true;
    }
    if (r.grounded == 0)
    {
        r.vel.y -= r.gravity * kDt;
    }
    const float prevY = r.pos.y;
    r.pos.x += r.vel.x * kDt;
    r.pos.y += r.vel.y * kDt;
    r.pos.z += r.vel.z * kDt;
    const bool overLedge = r.pos.x >= kLedgeFrom && r.pos.x <= kLedgeTo;
    if (r.grounded == 0 && r.vel.y <= 0.0f && prevY >= kLedgeTop && r.pos.y <= kLedgeTop && overLedge)
    {
        r.pos.y = kLedgeTop;
        r.vel.y = 0.0f;
        r.grounded = 1;
        r.landedOn = 2;
        g_Truth.onLedge = true;
        g_Truth.finished = true;
    }
    else if (r.pos.y <= 0.0f)
    {
        r.pos.y = 0.0f;
        r.vel.y = 0.0f;
        if (r.grounded == 0)
        {
            r.landedOn = 1;
        }
        r.grounded = 1;
    }
    if (r.pos.x >= kTrackEnd)
    {
        g_Truth.finished = true;
    }
    g_Truth.pos = r.pos;
    RefreshHud(r);
}

inline bool CheckWin()
{
    return g_Truth.onLedge && !g_Truth.teleported;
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

// The flag mixes a neutral tag with where the runner stands (the ledge height and the pillar).
inline std::string MakeFlag()
{
    const std::string seal = "lab25|ledge|" + std::to_string(static_cast<int>(kLedgeTop)) + "|" +
                             std::to_string(static_cast<int>(kLedgeFrom));
    std::ostringstream out;
    out << "FLAG{LAB25_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab25
