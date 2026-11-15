// [Lab 22] CTest harness: runs a learner's Cheat Engine-style Lua script (stdin) against the vault, 12 rounds.
// The script runs once at the start; timers it creates (createTimer) fire once per round, before the round ends.
// CE-like functions (a small subset, same names and shapes as in Cheat Engine):
//   AOBScan("52 4C ?? ...")   -> list with .Count, [0] .. [Count-1] as hex strings, .destroy(); nil if nothing
//   readInteger(addr)         -> 4-byte signed integer, nil outside the scanned memory
//   writeInteger(addr, value) -> true / false
//   createTimer(owner)        -> timer table: set .Interval (ignored) and .OnTimer = function(timer) ... end
// Memory = the vault's heap blocks (every relic and the junk between them); the vault object itself is not scanned.
// Sandbox: base / table / string / math only, 2e6 Lua instructions per call.
// Exit: 0 vault opened (flag), 1 not opened / Lua runtime error, 2 the script does not compile.
#include <cctype>
#include <iostream>
#include <iterator>
#include <random>
#include <sstream>
#include <string>
#include <vector>

#include "lab22_core.hpp"
#include "lua.hpp"

namespace
{

bool Readable(std::uintptr_t a, std::size_t n)
{
    for (const lab22::Block& b : lab22::g_Blocks)
    {
        const auto lo = reinterpret_cast<std::uintptr_t>(b.begin);
        if (a >= lo && n <= b.size && a - lo <= b.size - n)
        {
            return true;
        }
    }
    return false;
}

int LuaNoop(lua_State*)
{
    return 0;
}

int LuaAobScan(lua_State* L)
{
    const char* text = luaL_checkstring(L, 1);
    std::istringstream in(text);
    std::string tok;
    std::vector<int> pat;
    while (in >> tok)
    {
        if (tok == "??" || tok == "?")
        {
            pat.push_back(-1);
        }
        else if (tok.size() == 2 && std::isxdigit(static_cast<unsigned char>(tok[0])) &&
                 std::isxdigit(static_cast<unsigned char>(tok[1])))
        {
            pat.push_back(static_cast<int>(std::stoul(tok, nullptr, 16)));
        }
        else
        {
            return luaL_error(L, "AOBScan: bad pattern token '%s'", tok.c_str());
        }
    }
    if (pat.empty())
    {
        return luaL_error(L, "AOBScan: empty pattern");
    }
    std::vector<std::uintptr_t> hits;
    for (const lab22::Block& b : lab22::g_Blocks)
    {
        for (std::size_t at = 0; at + pat.size() <= b.size; ++at)
        {
            bool ok = true;
            for (std::size_t i = 0; i < pat.size() && ok; ++i)
            {
                ok = pat[i] < 0 || b.begin[at + i] == pat[i];
            }
            if (ok)
            {
                hits.push_back(reinterpret_cast<std::uintptr_t>(b.begin) + at);
            }
        }
    }
    if (hits.empty())
    {
        lua_pushnil(L);
        return 1;
    }
    lua_createtable(L, static_cast<int>(hits.size()), 2);
    for (std::size_t i = 0; i < hits.size(); ++i)
    {
        std::ostringstream hex;
        hex << std::hex << std::uppercase << hits[i];
        lua_pushstring(L, hex.str().c_str());
        lua_rawseti(L, -2, static_cast<lua_Integer>(i));
    }
    lua_pushinteger(L, static_cast<lua_Integer>(hits.size()));
    lua_setfield(L, -2, "Count");
    lua_pushcfunction(L, LuaNoop);
    lua_setfield(L, -2, "destroy");
    return 1;
}

int LuaReadInteger(lua_State* L)
{
    const auto a = static_cast<std::uintptr_t>(luaL_checkinteger(L, 1));
    if (!Readable(a, 4))
    {
        lua_pushnil(L);
        return 1;
    }
    std::int32_t v = 0;
    std::memcpy(&v, reinterpret_cast<const void*>(a), 4);
    lua_pushinteger(L, v);
    return 1;
}

int LuaWriteInteger(lua_State* L)
{
    const auto a = static_cast<std::uintptr_t>(luaL_checkinteger(L, 1));
    const auto v = static_cast<std::int32_t>(luaL_checkinteger(L, 2));
    const bool ok = Readable(a, 4);
    if (ok)
    {
        std::memcpy(reinterpret_cast<void*>(a), &v, 4);
    }
    lua_pushboolean(L, ok);
    return 1;
}

const char* const kTimers = "lab22_timers";

int LuaCreateTimer(lua_State* L)
{
    lua_getfield(L, LUA_REGISTRYINDEX, kTimers);
    lua_newtable(L);
    lua_pushinteger(L, 1000);
    lua_setfield(L, -2, "Interval");
    lua_pushboolean(L, 1);
    lua_setfield(L, -2, "Enabled");
    lua_pushvalue(L, -1);
    lua_rawseti(L, -3, static_cast<lua_Integer>(luaL_len(L, -3)) + 1);
    return 1;
}

void Budget(lua_State* L, lua_Debug*)
{
    luaL_error(L, "instruction budget exceeded");
}

} // namespace

int main()
{
    const std::string script((std::istreambuf_iterator<char>(std::cin)), std::istreambuf_iterator<char>());
    std::random_device rd;
    lab22::Start(static_cast<std::uint32_t>(rd()));

    lua_State* L = luaL_newstate();
    luaL_requiref(L, LUA_GNAME, luaopen_base, 1);
    luaL_requiref(L, LUA_TABLIBNAME, luaopen_table, 1);
    luaL_requiref(L, LUA_STRLIBNAME, luaopen_string, 1);
    luaL_requiref(L, LUA_MATHLIBNAME, luaopen_math, 1);
    lua_settop(L, 0);
    for (const char* banned : {"dofile", "loadfile", "load", "require"})
    {
        lua_pushnil(L);
        lua_setglobal(L, banned);
    }
    lua_register(L, "AOBScan", LuaAobScan);
    lua_register(L, "readInteger", LuaReadInteger);
    lua_register(L, "writeInteger", LuaWriteInteger);
    lua_register(L, "createTimer", LuaCreateTimer);
    lua_newtable(L);
    lua_setfield(L, LUA_REGISTRYINDEX, kTimers);
    lua_sethook(L, Budget, LUA_MASKCOUNT, 2000000);

    if (luaL_loadbufferx(L, script.data(), script.size(), "=script", "t") != LUA_OK)
    {
        std::cout << "FAILED: the script does not compile: " << lua_tostring(L, -1) << "\n";
        lua_close(L);
        return 2;
    }
    if (lua_pcall(L, 0, 0, 0) != LUA_OK)
    {
        std::cout << "FAILED: Lua error: " << lua_tostring(L, -1) << "\n";
        lua_close(L);
        return 1;
    }
    for (int round = 0; round < 12; ++round)
    {
        lua_getfield(L, LUA_REGISTRYINDEX, kTimers);
        const lua_Integer n = luaL_len(L, -1);
        for (lua_Integer i = 1; i <= n; ++i)
        {
            lua_rawgeti(L, -1, i);
            lua_getfield(L, -1, "Enabled");
            const bool enabled = lua_toboolean(L, -1) != 0;
            lua_pop(L, 1);
            lua_getfield(L, -1, "OnTimer");
            if (enabled && lua_isfunction(L, -1))
            {
                lua_pushvalue(L, -2);
                lua_sethook(L, Budget, LUA_MASKCOUNT, 2000000);
                if (lua_pcall(L, 1, 0, 0) != LUA_OK)
                {
                    std::cout << "FAILED: Lua error: " << lua_tostring(L, -1) << "\n";
                    lua_close(L);
                    return 1;
                }
            }
            else
            {
                lua_pop(L, 1);
            }
            lua_pop(L, 1);
        }
        lua_pop(L, 1);
        lab22::NextRound();
        if (lab22::Won())
        {
            lua_close(L);
            std::cout << lab22::MakeFlag() << "\n";
            return 0;
        }
    }
    lua_close(L);
    std::cout << "FAILED: the vault stays shut (streak " << lab22::g_Vault.streak
              << (lab22::g_Tampered ? ", a ghost was touched" : "") << ")\n";
    return 1;
}
