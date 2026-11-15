// ============================================================================
// [Lab 25] The Sky Ledge - runner physics, win check and flag (no I/O)
// ============================================================================
// Shared by lab25_physics.cpp (the target) and check/lab25_selftest.cpp (CTest).
// The runner moves right at a constant speed; one tick = 0.02 s, semi-implicit Euler:
//   vel.y -= gravity * dt;  pos += vel * dt.
// The ledge is the top of a pillar at height 12 between x = 40 and x = 44; landing needs a fall onto it from
// above. The track ends at x = 60. x = 42 (the middle of the pillar) comes 10.5 s after a standing jump; with a
// 6 m/s jump a gravity of 0.925 lands there (anything from about 0.893 to 0.96 does). The game logs the physics
// of every tick (gravity and velocity as the tick found them) and decides the landing by replaying that log from
// the start, so a position written by hand ("teleporting") or a jump in the air never counts, while edited physics
// does. The log itself lives in the heap: forging a whole consistent log is possible, but costs more than the
// physics edit (a known exception, guide section 6). Gravity and
// jump speed differ a little on every start. The screen shows a display cache (speed in km/h,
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
#include <vector>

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

// The game's log of the run since the last start: for every tick what the runner held when the tick began
// (position, velocity and gravity, exactly as read from the runner), and every jump the game accepted. The win is
// decided by running the physics of the log again from the start position (Replay), not by anything the runner or
// the game stores about the landing. Edited physics is replayed; a position that is not where the replayed physics
// put the runner means it was moved by hand, and the run does not count.
struct LogEntry
{
    std::uint32_t jump; // 1 a jump, 0 a tick
    float gravity;
    Vec3 pos;
    Vec3 vel;
};

constexpr std::size_t kMaxLog = 50 * 600; // ten minutes of game time, then the run is over

struct Run
{
    bool finished = false;
    std::vector<LogEntry> log;
};
inline Run g_Run{};

enum class Landing
{
    None,
    Ground,
    Ledge
};

// One tick of motion. Used by the game on the live runner and by Replay on its own copy, so both compute the same
// floats in the same order.
inline Landing Step(Vec3& pos, Vec3& vel, float gravity, std::uint32_t& grounded)
{
    if (grounded == 0)
    {
        vel.y -= gravity * kDt;
    }
    const float prevY = pos.y;
    pos.x += vel.x * kDt;
    pos.y += vel.y * kDt;
    pos.z += vel.z * kDt;
    const bool overLedge = pos.x >= kLedgeFrom && pos.x <= kLedgeTo;
    if (grounded == 0 && vel.y <= 0.0f && prevY >= kLedgeTop && pos.y <= kLedgeTop && overLedge)
    {
        pos.y = kLedgeTop;
        vel.y = 0.0f;
        grounded = 1;
        return Landing::Ledge;
    }
    if (pos.y <= 0.0f)
    {
        pos.y = 0.0f;
        vel.y = 0.0f;
        const bool wasInAir = grounded == 0;
        grounded = 1;
        return wasInAir ? Landing::Ground : Landing::None;
    }
    return Landing::None;
}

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
    g_Run.finished = false;
    g_Run.log.clear();
    RefreshHud(r);
}

inline void Jump(Runner& r)
{
    if (r.grounded != 0 && !g_Run.finished)
    {
        r.vel.y = r.jumpSpeed;
        r.grounded = 0;
        g_Run.log.push_back({1u, 0.0f, r.pos, r.vel});
    }
}

inline void Tick(Runner& r)
{
    if (g_Run.finished)
    {
        return;
    }
    g_Run.log.push_back({0u, r.gravity, r.pos, r.vel});
    const Landing l = Step(r.pos, r.vel, r.gravity, r.grounded);
    if (l == Landing::Ledge)
    {
        r.landedOn = 2;
        g_Run.finished = true;
    }
    else if (l == Landing::Ground)
    {
        r.landedOn = 1;
    }
    if (r.pos.x >= kTrackEnd || g_Run.log.size() >= kMaxLog)
    {
        g_Run.finished = true;
    }
    RefreshHud(r);
}

// Runs the logged physics again from the start position (0, 0, 0), standing. Every tick takes the velocity and
// gravity the runner had when that tick began; a logged jump puts the runner in the air and must start from the
// ground of the replayed run. The position the runner had at the start of every tick must be the replayed one (bit
// for bit: the same Step computes both). True if this run lands on the ledge (before the end of the track).
inline bool Replay(const std::vector<LogEntry>& log)
{
    Vec3 pos{};
    Vec3 vel{};
    std::uint32_t grounded = 1;
    for (const LogEntry& e : log)
    {
        if (e.jump != 0)
        {
            if (grounded == 0)
            {
                return false; // a jump in the air: the game took it only because "on the ground" was written
            }
            grounded = 0; // a jump the game accepted: the runner leaves the ground
            continue;
        }
        if (std::memcmp(&e.pos, &pos, sizeof(Vec3)) != 0)
        {
            return false; // moved by hand
        }
        vel = e.vel;
        const Landing l = Step(pos, vel, e.gravity, grounded);
        if (l == Landing::Ledge)
        {
            return true;
        }
        if (pos.x >= kTrackEnd)
        {
            return false;
        }
    }
    return false;
}

inline bool CheckWin()
{
    return Replay(g_Run.log);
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
