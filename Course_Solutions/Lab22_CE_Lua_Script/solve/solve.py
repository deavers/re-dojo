"""[Lab 22] Reference solution (SPOILER): the Cheat Engine Lua script, fed to check/lab22_selftest.

Every round the relic (0x20 bytes) moves: "RLC!" at +0x00, alive at +0x04 (1 for the live one, 0 for ghosts),
charge at +0x08. A timer scans for the header plus alive = 1 and writes the charge. In Cheat Engine the same script
runs from Table -> Show Cheat Table Lua Script (or the Lua engine window) while the game's run is going.
"""

SCRIPT = """\
local t = createTimer(nil)
t.Interval = 100
t.OnTimer = function(timer)
  local list = AOBScan("52 4C 43 21 01")
  if list == nil then return end
  if list.Count == 1 then
    writeInteger(tonumber(list[0], 16) + 8, 100)
  end
  list.destroy()
end
"""


def answer() -> str:
    return SCRIPT


def _timer(body: str) -> str:
    return "local t = createTimer(nil)\nt.Interval = 100\nt.OnTimer = function(timer)\n" + body + "\nend\n"


WRONG = [
    # No timer: one scan and one write when the script starts - only the first round is right.
    'local list = AOBScan("52 4C 43 21 01")\nwriteInteger(tonumber(list[0], 16) + 8, 100)\n',
    # Header only: the ghosts match too, and the first match written is soon a ghost.
    _timer('  local list = AOBScan("52 4C 43 21")\n  writeInteger(tonumber(list[0], 16) + 8, 100)'),
    # Header only, every match written: ghosts touched.
    _timer('  local list = AOBScan("52 4C 43 21")\n'
           '  for i = 0, list.Count - 1 do writeInteger(tonumber(list[i], 16) + 8, 100) end'),
    # The address found once at the start, written every round: from round two on it is a ghost.
    'local first = tonumber(AOBScan("52 4C 43 21 01")[0], 16)\n'
    + _timer("  writeInteger(first + 8, 100)"),
    # Right relic, wrong charge (99), wrong field (+4: alive, kind, round).
    _timer('  local list = AOBScan("52 4C 43 21 01")\n  writeInteger(tonumber(list[0], 16) + 8, 99)'),
    _timer('  local list = AOBScan("52 4C 43 21 01")\n  writeInteger(tonumber(list[0], 16) + 4, 100)'),
    # Sandbox: os is not there (runtime error), an endless loop hits the instruction budget.
    _timer("  os.exit(0)"),
    _timer("  while true do end"),
    # Does not compile (exit 2).
    "local t = createTimer(nil\n",
]
