// ============================================================================
// [Lab 42] The Shade in the Lens - software renderer state, win check and flag (no I/O)
// ============================================================================
// Shared by lab42_view_matrix.cpp (the target) and check/lab42_selftest.cpp (CTest).
// The renderer keeps only the combined view-projection matrix: the camera position and direction exist
// while the scene is built and are not stored anywhere. The matrix is stored column-major (OpenGL order):
// element (row r, column c) is viewProj[c * 4 + r]. Screen space: x to the right, y down, origin top-left:
//   clip = M * (x, y, z, 1);  ndc = clip.xyz / clip.w;
//   screenX = (ndc.x + 1) / 2 * width;  screenY = (1 - ndc.y) / 2 * height;  depth = clip.w.
// All scene math is double precision with + - * / and sqrt only, so every compiler builds the same floats.
// ============================================================================
#pragma once

#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <sstream>
#include <string>

namespace lab42
{

constexpr std::uint32_t kKindLantern = 1;
constexpr std::uint32_t kKindShade = 2;
constexpr std::uint32_t kFlagDrawn = 0x01;
constexpr std::size_t kEntities = 8;
constexpr std::uint32_t kWidth = 1280;
constexpr std::uint32_t kHeight = 720;
constexpr double kFocal = 1.5; // 1 / tan(fov / 2), fixed
constexpr double kNear = 0.1;
constexpr double kFar = 1000.0;
constexpr double kTolerancePx = 0.5;
constexpr double kToleranceDepth = 0.02;

struct Overlay
{
    float markerX;        // +0x00
    float markerY;        // +0x04
    float depth;          // +0x08  distance in front of the camera (clip.w), for the marker's size
    std::uint32_t shown;  // +0x0C
};

struct Entity
{
    std::uint32_t id;     // +0x00
    std::uint32_t kind;   // +0x04
    float pos[3];         // +0x08
    std::int32_t hp;      // +0x14
    std::uint32_t flags;  // +0x18
    std::uint32_t pad;    // +0x1C
};

struct Renderer
{
    std::uint32_t width;          // +0x00
    std::uint32_t height;         // +0x04
    std::uint64_t frame;          // +0x08
    float viewProj[16];           // +0x10  column-major
    Overlay overlay;              // +0x50  the marker the HUD draws
    Entity entities[kEntities];   // +0x60
};

static_assert(offsetof(Renderer, viewProj) == 0x10, "viewProj offset");
static_assert(offsetof(Renderer, overlay) == 0x50, "overlay offset");
static_assert(offsetof(Overlay, depth) == 0x08, "depth offset");
static_assert(offsetof(Overlay, shown) == 0x0C, "shown offset");
static_assert(offsetof(Renderer, entities) == 0x60, "entities offset");
static_assert(sizeof(Entity) == 0x20, "Entity size");
static_assert(sizeof(Renderer) == 0x160, "Renderer size");

inline Renderer g_Renderer{};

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
    // Uniform double in [lo, hi) from 24 bits: exact in every implementation.
    double Uniform(double lo, double hi)
    {
        return lo + (hi - lo) * (static_cast<double>(Next() & 0xFFFFFFu) / 16777216.0);
    }
};

struct V3
{
    double x, y, z;
};

inline V3 Normalize(V3 v)
{
    const double len = std::sqrt(v.x * v.x + v.y * v.y + v.z * v.z);
    return {v.x / len, v.y / len, v.z / len};
}

inline double Dot(V3 a, V3 b)
{
    return a.x * b.x + a.y * b.y + a.z * b.z;
}

inline V3 Cross(V3 a, V3 b)
{
    return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x};
}

struct Scene
{
    float viewProj[16];
    float pos[kEntities][3];
    std::size_t shade;
};

// Builds the scene of one run. Same seed, same floats - the selftest uses it as the truth.
inline Scene BuildScene(std::uint32_t seed)
{
    Rng rng{seed | 1u};
    const V3 eye{rng.Uniform(-50.0, 50.0), rng.Uniform(2.0, 20.0), rng.Uniform(-50.0, 50.0)};
    V3 fwd{rng.Uniform(-1.0, 1.0), rng.Uniform(-0.3, 0.1), rng.Uniform(-1.0, 1.0)};
    if (std::fabs(fwd.x) + std::fabs(fwd.z) < 0.25)
    {
        fwd.z = 1.0;
    }
    const V3 f = Normalize(fwd);
    const V3 r = Normalize(Cross(f, V3{0.0, 1.0, 0.0}));
    const V3 u = Cross(r, f);
    const double aspect = static_cast<double>(kWidth) / static_cast<double>(kHeight);
    const double view[4][4] = {{r.x, r.y, r.z, -Dot(r, eye)},
                               {u.x, u.y, u.z, -Dot(u, eye)},
                               {-f.x, -f.y, -f.z, Dot(f, eye)},
                               {0.0, 0.0, 0.0, 1.0}};
    const double proj[4][4] = {{kFocal / aspect, 0.0, 0.0, 0.0},
                               {0.0, kFocal, 0.0, 0.0},
                               {0.0, 0.0, (kFar + kNear) / (kNear - kFar), 2.0 * kFar * kNear / (kNear - kFar)},
                               {0.0, 0.0, -1.0, 0.0}};
    Scene sc{};
    for (int row = 0; row < 4; ++row)
    {
        for (int col = 0; col < 4; ++col)
        {
            double sum = 0.0;
            for (int k = 0; k < 4; ++k)
            {
                sum += proj[row][k] * view[k][col];
            }
            sc.viewProj[col * 4 + row] = static_cast<float>(sum);
        }
    }
    for (std::size_t i = 0; i < kEntities; ++i)
    {
        const double nx = rng.Uniform(-0.8, 0.8);
        // Never near the horizontal middle line of the screen (|ndc.y| >= 0.05): a marker whose y was not flipped
        // lands at least 36 px off, so forgetting the flip never happens to be right.
        const double t = rng.Uniform(-1.0, 1.0);
        const double ny = t < 0.0 ? -0.05 + 0.65 * t : 0.05 + 0.65 * t;
        const double d = rng.Uniform(8.0, 80.0);
        const double sx = nx * d * aspect / kFocal;
        const double sy = ny * d / kFocal;
        sc.pos[i][0] = static_cast<float>(eye.x + f.x * d + r.x * sx + u.x * sy);
        sc.pos[i][1] = static_cast<float>(eye.y + f.y * d + r.y * sx + u.y * sy);
        sc.pos[i][2] = static_cast<float>(eye.z + f.z * d + r.z * sx + u.z * sy);
    }
    sc.shade = rng.Next() % kEntities;
    return sc;
}

inline void Reset(Renderer& rd, std::uint32_t seed)
{
    const Scene sc = BuildScene(seed);
    rd = Renderer{};
    rd.width = kWidth;
    rd.height = kHeight;
    std::memcpy(rd.viewProj, sc.viewProj, sizeof(rd.viewProj));
    for (std::size_t i = 0; i < kEntities; ++i)
    {
        Entity& e = rd.entities[i];
        e.id = 300 + static_cast<std::uint32_t>(i);
        e.kind = (i == sc.shade) ? kKindShade : kKindLantern;
        std::memcpy(e.pos, sc.pos[i], sizeof(e.pos));
        e.hp = 50;
        e.flags = (i == sc.shade) ? 0u : kFlagDrawn;
    }
}

// Projects a point with the stored matrix (column-major), in double; depth = clip.w. False if behind the camera.
inline bool WorldToScreen(const float m[16], const float p[3], std::uint32_t w, std::uint32_t h, double& x, double& y,
                          double& depth)
{
    double clip[4];
    for (int row = 0; row < 4; ++row)
    {
        clip[row] = static_cast<double>(m[0 * 4 + row]) * p[0] + static_cast<double>(m[1 * 4 + row]) * p[1] +
                    static_cast<double>(m[2 * 4 + row]) * p[2] + static_cast<double>(m[3 * 4 + row]);
    }
    if (clip[3] <= 0.0)
    {
        return false;
    }
    depth = clip[3];
    x = (clip[0] / clip[3] + 1.0) * 0.5 * w;
    y = (1.0 - clip[1] / clip[3]) * 0.5 * h;
    return true;
}

// The marker must sit on the hidden Shade at its depth, and the scene itself must be untouched.
// The renderer exactly as Reset builds it for this seed (frame and overlay aside).
inline bool SceneUntouched(const Renderer& rd, std::uint32_t seed)
{
    Renderer ref{};
    Reset(ref, seed);
    return rd.width == ref.width && rd.height == ref.height &&
           std::memcmp(rd.viewProj, ref.viewProj, sizeof(ref.viewProj)) == 0 &&
           std::memcmp(rd.entities, ref.entities, sizeof(ref.entities)) == 0;
}

// The game draws entity i only if it is a lantern of the built scene and the entity and the matrix are untouched:
// flipping the Shade's flags or kind, or moving a lantern onto the Shade, never puts the Shade's spot on screen.
inline bool MayDraw(const Renderer& rd, std::uint32_t seed, std::size_t i)
{
    Renderer ref{};
    Reset(ref, seed);
    return (ref.entities[i].flags & kFlagDrawn) != 0 &&
           std::memcmp(&rd.entities[i], &ref.entities[i], sizeof(Entity)) == 0 &&
           std::memcmp(rd.viewProj, ref.viewProj, sizeof(ref.viewProj)) == 0;
}

inline bool CheckWin(const Renderer& rd, std::uint32_t seed)
{
    const Scene sc = BuildScene(seed);
    if (!SceneUntouched(rd, seed))
    {
        return false; // matrix, positions, ids, kinds, hit points and flags as built
    }
    double x = 0.0, y = 0.0, depth = 0.0;
    if (!WorldToScreen(sc.viewProj, sc.pos[sc.shade], kWidth, kHeight, x, y, depth) || rd.overlay.shown != 1)
    {
        return false;
    }
    const double mx = rd.overlay.markerX, my = rd.overlay.markerY;
    return std::fabs(mx - x) <= kTolerancePx && std::fabs(my - y) <= kTolerancePx &&
           std::fabs(static_cast<double>(rd.overlay.depth) - depth) <= kToleranceDepth;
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

// The flag mixes a neutral tag, the run's seed and the id of the entity the marker sits on.
inline std::string MakeFlag(const Renderer& rd, std::uint32_t seed)
{
    const Scene sc = BuildScene(seed);
    const std::string seal = "lab42|" + std::to_string(seed) + "|" + std::to_string(rd.entities[sc.shade].id);
    std::ostringstream out;
    out << "FLAG{LAB42_" << std::hex << std::uppercase << std::setw(16) << std::setfill('0') << Fnv1a64(seal) << "}";
    return out.str();
}

} // namespace lab42
