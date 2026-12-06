# RE:DOJO

Interactive reverse engineering and offline game hacking progression workbook: 29 difficulty tiers (`F-` to `SSS++`), 18 compilable C++20 labs and crackmes, a Top 200 offline game reference list, an automated 5-axis artifact grader, and a standalone web app.

[![Live Web App](https://img.shields.io/badge/Web_App-deavers.github.io%2Fre--dojo-b8321d?style=flat-square)](https://deavers.github.io/re-dojo/)
[![Scope](https://img.shields.io/badge/Scope-Strictly_Offline-1a6f47?style=flat-square)](./SECURITY.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-5c564c?style=flat-square)](./LICENSE)

[Launch Web App](https://deavers.github.io/re-dojo/) | [Quick Start](#quick-start) | [C++20 Practice Dojo](#in-repo-practice-dojo-18-c20-labs--crackmes) | [29-Tier Campaign](#29-tier-campaign-f--to-sss) | [Top 200 Games](#top-200-offline-games-for-reverse-engineering-001-to-200) | [Hall of Fame](#verified-hall-of-fame) | [Security Policy](./SECURITY.md)

> [!NOTE]
> **Educational & Offline Safe Harbor ([`SECURITY.md`](./SECURITY.md)):** Every practice binary, Cheat Engine table (`.CT`), crackme, and script in this repository targets strictly local, offline, single-player games, open-source software, emulators, and self-written C++ binaries under 17 U.S.C. 1201(f) and EU Directive 2009/24/EC interoperability and educational research exemptions. No multiplayer cheats, online services, anti-cheat bypasses, or piracy.

---

## Current Progress Card

<!-- RPG_CARD_START -->
| Adventurer | Current Rank | Total EXP | Tiers Cleared | Rank-Up Trial |
| :--- | :--- | :--- | :--- | :--- |
| `New Challenger` | **Tier F- (Unranked Novice)** | `0 EXP` (0/142, 0%) | `[--------------------]` 0/29 | `[---]` 0/3 TP in `F-` |

<details>
<summary>Passive Skill Tree (8 Stages)</summary>

- `[ ]` Stage 1: Memory Scanning & Bitmasks
- `[ ]` Stage 2: Pointer Chains & Auto Assembler
- `[ ]` Stage 3: Shared Code Entity Filters
- `[ ]` Stage 4: .NET & Unity Mono Dissection
- `[ ]` Stage 5: C++ VMT & Internal DLL Hooks
- `[ ]` Stage 6: UE4/5 SDK & 3D WorldToScreen Math
- `[ ]` Stage 7: IL2CPP & Custom Bytecode VMs
- `[ ]` Stage 8: Symbolic Z3, O-LLVM & VMI

</details>
<!-- RPG_CARD_END -->

---

## Quick Start

Choose how you want to track progress:

1. **In your browser (zero setup):** Open [deavers.github.io/re-dojo](https://deavers.github.io/re-dojo/) or local [`docs/index.html`](./docs/index.html). Progress, EXP, custom targets, and theme preference stay private in your browser's `localStorage`.
2. **Compile all 18 local C++20 practice binaries:** Run `.\build_all.bat` on Windows (MSVC or MinGW). Compiled targets land in `build/bin/`. Each lab supports **Apprentice Mode** (guided addresses) and **Hardcore Mode** (blind RE).
3. **Track in Markdown and sync via CLI:** Toggle `- [ ]` to `- [x]` in the campaign below, then recalculate your card:

```powershell
# Recalculate the README card after checking quests
.\update_progress.bat --name "YourHandle"

# Grade any .CT table, C++ trainer, DLL, or Python solver (0.5 to 10.0)
python Tools_and_Scripts/auto_artifact_grader.py Game_Hacking/PvZ.CT

# Sync an exported player_progress.json from the web app into README.md
python Tools_and_Scripts/rpg_manager.py --from-json

# Load author preset or reset back to Tier F-
python Tools_and_Scripts/rpg_manager.py --preset deavers
python Tools_and_Scripts/rpg_manager.py --reset
```

### How Rank-Up Works (Breakthrough Rule)
Every tier requires **3 Tier Points (`3 TP`)** to clear:
- **Standard mastery (`+1 TP`):** Complete any quest in your current tier. Three quests clear the tier and promote you.
- **Breakthrough (`+3 TP`):** Complete one quest in a higher tier to clear your current tier immediately.

---

## Repository Structure

```text
re-dojo/
├── Course_Solutions/     # 10 progressive C++20 game-hacking and memory labs (F- to A+)
├── Crackmes_and_CTF/     # 8 progressive binary auditing, keygen, VM, and Z3 crackmes (F+ to SSS-)
├── Game_Hacking/         # Verified Cheat Engine tables (.CT), AOB scripts, and Lua helpers
├── Tools_and_Scripts/    # External trainer, 3D W2S math, internal DLL skeleton, Python RE toolkit & web builder
├── data/                 # Top 200 games DB, custom targets (5-axis rubric), and leaderboard JSON
├── docs/                 # Standalone GitHub Pages web app (docs/index.html)
├── build_all.bat         # One-click compiler for all 18 C++20 labs and crackmes
└── update_progress.bat   # Local README character card updater
```

---

## In-Repo Practice Dojo (18 C++20 Labs & Crackmes)

Each binary builds directly on the previous concept (`N + 1` progression):

| ID | Tier | Diff | Source File | Prerequisite | Concept Practiced |
| :-: | :-: | :-: | :--- | :--- | :--- |
| **Lab 01** | `F-` | `0.1` | [`lab01_static_scalars.cpp`](./Course_Solutions/Lab01_Static_Scalars/lab01_static_scalars.cpp) | None | Exact 4-byte integer scans (`HP`, `Gold`, `Arrows`) and value freezing |
| **Lab 02** | `F` | `0.5` | [`lab02_datatypes_bitmasks.cpp`](./Course_Solutions/Lab02_Data_Types_and_Bitmasks/lab02_datatypes_bitmasks.cpp) | Exact scans | IEEE-754 `Float`, `Int16` durability, and 8-bit status bitmask (`0x80`) |
| **CM 01** | `F+` | `0.7` | [`crackme01_strings.cpp`](./Crackmes_and_CTF/01_Apprentice_Gate/crackme01_strings.cpp) | Terminal I/O | `.rdata` plaintext strings vs runtime stack strings in Ghidra/x64dbg |
| **Lab 03** | `E-` | `1.3` | [`lab03_grid_minesweeper.cpp`](./Course_Solutions/Lab03_2D_Arrays_and_Structures/lab03_grid_minesweeper.cpp) | Byte inspection | Contiguous C structs and reading a hidden 6x6 trap grid in Hex View |
| **Lab 04** | `E` | `1.8` | [`lab04_pointer_chains.cpp`](./Course_Solutions/Lab04_MultiLevel_Pointers/lab04_pointer_chains.cpp) | Struct offsets | Dynamic heap reallocations (`new`/`delete`) and 3-level pointer chains |
| **CM 02** | `E` | `1.9` | [`crackme02_serial_math.cpp`](./Crackmes_and_CTF/02_Mathematical_Lock/crackme02_serial_math.cpp) | Assembly jumps | Reversing `AAAA-BBBB-CCCC` arithmetic and writing a Python keygen |
| **Lab 05** | `E+` | `2.3` | [`lab05_code_injection.cpp`](./Course_Solutions/Lab05_Code_Injection_and_NOP/lab05_code_injection.cpp) | Heap pointers | Hardware breakpoints ("what writes"), `NOP` (`0x90`), and Auto Assembler `alloc` |
| **Lab 06** | `D` | `3.0` | [`lab06_shared_code.cpp`](./Course_Solutions/Lab06_Shared_Code_Disambiguation/lab06_shared_code.cpp) | Auto Assembler | Shared engine code: filtering `victim->factionId` (`[rcx+08]`) |
| **CM 03** | `D` | `3.1` | [`crackme03_xor_rol.cpp`](./Crackmes_and_CTF/03_XOR_and_Rol_Cipher/crackme03_xor_rol.cpp) | Decompiler math | Bitwise rotation (`ROL8`/`ROR8`) and index-dependent `XOR` inversion |
| **Lab 07** | `C-` | `3.8` | [`lab07_vtable_reclass.cpp`](./Course_Solutions/Lab07_ReClass_and_VMT_Hooking/lab07_vtable_reclass.cpp) | Class pointers | C++ polymorphism, ReClass.NET, and virtual method table (`vptr`) swaps |
| **CM 04** | `C` | `4.3` | [`crackme04_binary_license.cpp`](./Crackmes_and_CTF/04_Struct_License_File/crackme04_binary_license.cpp) | Bitwise checksums | File format RE: reversing a packed 24-byte `license.dat` struct |
| **Lab 08** | `B-` | `5.0` | [`lab08_3d_w2s_simulator.cpp`](./Course_Solutions/Lab08_3D_Math_and_WorldToScreen/lab08_3d_w2s_simulator.cpp) | Reconstructed structs | 3D vectors (`Vec3`), camera Pitch/Yaw Euler angles (`atan2`), 4x4 `ViewMatrix` |
| **CM 05** | `B` | `5.5` | [`crackme05_antidebug.cpp`](./Crackmes_and_CTF/05_AntiDebug_Sentinel/crackme05_antidebug.cpp) | x64dbg breakpoints | Bypassing `IsDebuggerPresent`, `PEB`, and `0xCC` (`INT3`) scans + FNV-1a |
| **Lab 09** | `B+` | `5.8` | [`lab09_internal_hook_target.cpp`](./Course_Solutions/Lab09_Internal_DLL_and_Hooks/lab09_internal_hook_target.cpp) | Engine structs | Internal DLL injection: invoking internal engine functions via RVA |
| **CM 06** | `A` | `6.8` | [`crackme06_bytecode_vm.cpp`](./Crackmes_and_CTF/06_Custom_Stack_VM/crackme06_bytecode_vm.cpp) | Switch dispatchers | Virtualization: reversing a custom 12-opcode stack VM and writing a disassembler |
| **Lab 10** | `A+` | `7.2` | [`lab10_integrity_boss.cpp`](./Course_Solutions/Lab10_Integrity_and_AntiTamper_Boss/lab10_integrity_boss.cpp) | VMT & hooks | Boss lab: bypassing `.text` CRC32 integrity hashing and XOR-encrypted RAM |
| **CM 07** | `S` | `7.8` | [`crackme07_cff_mba.cpp`](./Crackmes_and_CTF/07_Control_Flow_Maze_and_MBA/crackme07_cff_mba.cpp) | VM state loops | O-LLVM control-flow flattening and mixed boolean-arithmetic (MBA) |
| **CM 08** | `SSS-` | `9.2` | [`crackme08_z3_symbolic.cpp`](./Crackmes_and_CTF/08_Symbolic_Execution_Vault/crackme08_z3_symbolic.cpp) | Algebraic systems | Symbolic execution: solving coupled SMT equations with Z3 |

---

## Verified Hall of Fame

Entries in [`data/leaderboard.json`](./data/leaderboard.json) count only quests backed by a verifiable artifact in the repository (`.CT` table, keygen, or technical writeup) scored by the deterministic **5-Axis Technical Rubric**.

| Rank | Adventurer | Class | Verified Tier | Max Diff | Verified EXP | Proof Artifacts |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **#1** | `deavers` (Author) | Low-Level Systems Alchemist | **Tier C** | `4.1 / 10` | `6,850 EXP` | [`PvZ.CT`](./Game_Hacking/PvZ.CT), [`UT99.CT`](./Game_Hacking/UnrealTournament_UT99.CT), [`isaac-ng.CT`](./Game_Hacking/isaac-ng.CT), [`StreetsOfRogue_v98.CT`](./Game_Hacking/StreetsOfRogue_v98.CT) |
| **#2** | Open slot | Clone, solve quests, submit PR | `F-` to `SSS++` | - | - | Add verified artifacts to [`data/leaderboard.json`](./data/leaderboard.json) |

<details>
<summary><strong>Author's completed .CT artifacts in Game_Hacking/ (4 tables)</strong></summary>

| Target Binary | Game Title | Engine / Arch | Tier | Difficulty | Artifact |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `PlantsVsZombies.exe` | **Plants vs. Zombies GOTY** | PopCap Framework (x86) | **E+** | `2.1 / 10` | [`PvZ.CT`](./Game_Hacking/PvZ.CT) |
| `UnrealTournament.exe` | **Unreal Tournament 99** | Unreal Engine 1 (x86) | **D** | `2.9 / 10` | [`UnrealTournament_UT99.CT`](./Game_Hacking/UnrealTournament_UT99.CT) |
| `isaac-ng.exe` | **The Binding of Isaac: Repentance** | Custom C++20 Engine (x86) | **C-** | `3.8 / 10` | [`isaac-ng.CT`](./Game_Hacking/isaac-ng.CT) |
| `StreetsOfRogue.exe` | **Streets of Rogue (v98)** | Unity Engine Mono (x64) | **C** | `4.1 / 10` | [`StreetsOfRogue_v98.CT`](./Game_Hacking/StreetsOfRogue_v98.CT) |

</details>

---

## 29-Tier Campaign (`F-` to `SSS++`)

Expand any Act below to check off quests locally. Run `.\update_progress.bat` after toggling `- [x]` checkboxes to update your top progress card.

<details open>
<summary><strong>Act I: Novice Grounds (Tiers F- to E--)</strong></summary>

### Tier `F-` : White-Box Zero (Exact Scalar Memory) | `Difficulty: 0.1-0.2 / 10` | `100 EXP/Quest`
* **Prerequisite:** None.
* **New Concept:** Virtual memory addresses, 32-bit signed integers (`4 Bytes`), Exact Value Scanning, and freezing values in Cheat Engine.

- [ ] **[In-Repo Lab 01, Bronze]:** Compile and run [`lab01_static_scalars.exe`](./Course_Solutions/Lab01_Static_Scalars/lab01_static_scalars.cpp) in Apprentice Mode, attach Cheat Engine, and freeze `g_HeroHP` and `g_Arrows`.
- [ ] **[In-Repo Lab 01, Gold]:** Restart [`lab01_static_scalars.exe`](./Course_Solutions/Lab01_Static_Scalars/lab01_static_scalars.cpp) in Hardcore Blind Mode (addresses hidden), scan for `g_Gold` (`50`), set it to `999,999`, and defeat the Slime King.
- [ ] **[Toolcraft]:** Save your first `.CT` Cheat Table with locked entries for `HP`, `Arrows`, and `Gold`, and inspect its XML structure in a text editor.
- [ ] **[Own Game Project]:** **Bulánci-Kitty / Bonanza-Clone (C / C++17 SDL2)**: Attach Cheat Engine to your own compiled SDL2 game and verify where global/player variables sit in RAM.
- [ ] **[Software Audit]:** **Windows Calculator / Simple CLI Counter**: Attach Cheat Engine or System Informer to inspect `.text`, `.rdata`, `.data`, `Heap`, and `Stack` regions.

---

### Tier `F` : Data Representations, IEEE-754 Floats & Bitmasks | `Difficulty: 0.3-0.5 / 10` | `120 EXP/Quest`
* **Prerequisite:** Exact 4-Byte scanning (`Tier F-`).
* **New Concept:** `Float` (32-bit IEEE-754), `Double` (64-bit), `2-Byte Int16`, `Unknown Initial Value` scans, and 8-bit status bitmasks (`0x01`, `0x80`).

- [ ] **[In-Repo Lab 02, Bronze]:** Run [`lab02_datatypes_bitmasks.exe`](./Course_Solutions/Lab02_Data_Types_and_Bitmasks/lab02_datatypes_bitmasks.cpp), scan for `g_ManaPool` (`Float`) using `Decreased Value` after casting Arcane Bolt, and set it to `999.0f`.
- [ ] **[In-Repo Lab 02, Gold]:** In Hardcore Mode, locate `g_ShieldDurability` (`2 Bytes`) and `g_StatusBitmask` (`1 Byte`), clear debuff bits, and set bit 7 (`0x80` = `128`, `DIVINE_BLESSING`) to open the Sanctuary Seal.
- [ ] **[Toolcraft]:** Write a Python one-liner using `struct.pack('<f', 85.5).hex()` to inspect IEEE-754 float hex bytes (`00 00 AB 42`).
- [ ] **[Game Target]:** **Self-Written OOP VTable Lab (`vtable_lab.exe`)**: Compile a C++ class with `float health` and `uint8_t flags` and inspect its raw bytes in Cheat Engine Hex View.

---

### Tier `F+` : Unprotected State, Clickers & Stack Strings | `Difficulty: 0.6-0.8 / 10` | `150 EXP/Quest`
* **Prerequisite:** Float/Double scanning and byte inspection (`Tier F`).
* **New Concept:** Static string analysis (`.rdata` vs runtime stack strings in Ghidra/x64dbg), `Double` counters, Speedhack timers, and emulated retro RAM banks.

- [ ] **[In-Repo Crackme 01, Bronze]:** Open [`crackme01_strings.exe`](./Crackmes_and_CTF/01_Apprentice_Gate/crackme01_strings.cpp) in x64dbg or Ghidra, locate the Stage 1 `.rdata` string, and pass Gate 1.
- [ ] **[In-Repo Crackme 01, Gold]:** Recover the 13-character stack string in Stage 2 of [`crackme01_strings.exe`](./Crackmes_and_CTF/01_Apprentice_Gate/crackme01_strings.cpp) without patching the binary.
- [ ] **[Game Target]:** **Banana / Clicker Heroes / Cookie Clicker / Upload Labs**: Scan for `Double` currency counters, test Speedhack, and audit unencrypted JSON/PlayerPrefs saves.
- [ ] **[Game Target]:** **Zup! S & Zup! Zero / Optika / Puzzle Chambers**: Locate level-win boolean flags (`0` -> `1`) and explosion impulse floats.
- [ ] **[Emulator Target]:** **SEGA Mega Drive & Genesis Classics (`Bonanza Bros.`, `Streets of Rage`, `Golden Axe`)**: Locate the contiguous 64 KB emulated Motorola 68000 RAM block and lock lives/health.

---

### Tier `E--` : Purpose-Built Educational RE Labs | `Difficulty: 1.0-1.2 / 10` | `180 EXP/Quest`
* **Prerequisite:** Value scanning, data types, and string lookup (`Tiers F-` to `F+`).
* **New Concept:** Hardware/software breakpoints, single/multi-level pointers, and live assembly patching.

- [ ] **[Official Tutorial]:** **Cheat Engine Built-in Tutorial (`Tutorial-x86_64.exe`)**: Complete Steps 1 through 9.
- [ ] **[Graphical Tutorial]:** **Cheat Engine Graphical Tutorial (`gtutorial-x86_64.exe`)**: Complete all 3 graphical mini-games.
- [ ] **[Educational Game]:** **Squally**: Solve platformer RPG puzzles by editing live x86 assembly instructions (`ADD`, `SUB`, `XOR`, `JMP`).
- [ ] **[Educational Game]:** **PwnAdventure 3 (Offline Client & Local Server)**: Patch speed/jump multipliers and inspect `GameLogic.dll`.
- [ ] **[Embedded CTF]:** **Microcorruption (MSP430 Simulator)**: Solve Tutorial, New Orleans, Sydney, and Hanoi locks.

</details>

<details>
<summary><strong>Act II: The 32-Bit Frontier (Tiers E- to D+)</strong></summary>

### Tier `E-` : Desktop Win32 Classics (Static 2D Grids & Structs) | `Difficulty: 1.3-1.6 / 10` | `220 EXP/Quest`
* **Prerequisite:** Byte scanning and memory browsing (`Act I`).
* **New Concept:** Contiguous C structs (`#pragma pack`), static 2D byte arrays (`board[row][col]`), and Win32 `SendMessageW` tracing.

- [ ] **[In-Repo Lab 03, Bronze]:** Run [`lab03_grid_minesweeper.exe`](./Course_Solutions/Lab03_2D_Arrays_and_Structures/lab03_grid_minesweeper.cpp), locate the 36-byte `board[6][6]` array in Hex View, and map out `0x77` Relics and `0x8F` Traps.
- [ ] **[In-Repo Lab 03, Gold]:** Collect all 3 Relics in Hardcore Mode without stepping on a `0x8F` trap (or zero out traps in RAM).
- [ ] **[Desktop Classic]:** **Windows Minesweeper (`winmine.exe`)**: Locate the static 2D minefield array (`0x01005340`, `0x8F` = mine), freeze the timer, and invoke the Win routine.
- [ ] **[Desktop Classic]:** **3D Pinball: Space Cadet (`pinball.exe`) & Solitaire / SkiFree**: Lock remaining balls, edit plunger physics floats, and patch illegal move checks (`JNZ` -> `JMP`).
- [ ] **[Game Target]:** **Codename Gordon**: Scan 2D Half-Life sidescroller health/ammo and gravity gun charge floats.
- [ ] **[Software Audit]:** **Notepad++ / HxD (`Scintilla.dll`)**: Locate the active text buffer in RAM and trace Win32 `WM_COMMAND` message IDs in x64dbg.

---

### Tier `E` : Beginner 3D Sandboxes, Multi-Pointers & Serial Keygenning | `Difficulty: 1.7-2.0 / 10` | `260 EXP/Quest`
* **Prerequisite:** Contiguous C structs (`Tier E-`).
* **New Concept:** Dynamic heap allocations (`new`/`malloc`), multi-level pointer chains (`[[Base + o1] + o2]`), `LocalPlayer`/`EntityList` structs, and keygens.

- [ ] **[In-Repo Lab 04]:** Conquer all 5 Dungeon Floors in [`lab04_pointer_chains.exe`](./Course_Solutions/Lab04_MultiLevel_Pointers/lab04_pointer_chains.cpp) with a 3-level pointer chain rooted at `g_WorldManager`.
- [ ] **[In-Repo Crackme 02]:** Reverse `ValidateSerialKey()` in [`crackme02_serial_math.exe`](./Crackmes_and_CTF/02_Mathematical_Lock/crackme02_serial_math.cpp) using Ghidra and write a Python keygen for `AAAA-BBBB-CCCC`.
- [ ] **[Toolcraft]:** Compile and run [`external_memory_trainer.exe`](./Tools_and_Scripts/01_External_Trainer_Template/external_memory_trainer.cpp) (`OpenProcess` + `RPM`/`WPM` + `ResolvePointerChain`) against Lab 04.
- [ ] **[Game Target]:** **AssaultCube (`ac_client.exe`)**: Locate `LocalPlayer` (`0x50F4F4`), `EntityList`, Health, Ammo, Recoil, and Pitch/Yaw ViewAngles.
- [ ] **[Game Target]:** **Aim Hero & 3D Aim Trainer**: Locate 3D target sphere coordinates `(X, Y, Z)`, target lifetime floats, and camera Pitch/Yaw angles.
- [ ] **[Game Target]:** **Quake III Arena (`ioquake3`) / Cube 2: Sauerbraten / SuperTuxKart**: Inspect `centity_t` structs, velocity vectors, and nitro boost floats.

---

### Tier `E+` : Casual 32-bit C++ Frameworks & Auto Assembler Injection | `Difficulty: 2.1-2.4 / 10` | `300 EXP/Quest`
* **Prerequisite:** Multi-level pointer chains (`Tier E`).
* **New Concept:** Hardware breakpoints ("what writes"), `NOP` (`0x90`) patching, Auto Assembler (`.CEA`) code caves (`alloc`, `jmp`), and AOB signatures.

- [ ] **[In-Repo Lab 05]:** Clear [`lab05_code_injection.exe`](./Course_Solutions/Lab05_Code_Injection_and_NOP/lab05_code_injection.cpp) by `NOP`ing stamina subtraction in `ConsumeStamina()` and injecting a code cave into `GainExperience()`.
- [ ] **[Toolcraft]:** Run [`pe_and_aob_scanner.py`](./Tools_and_Scripts/04_Python_RE_Toolkit/pe_and_aob_scanner.py) to scan a compiled binary for wildcard AOB patterns and section Shannon entropy.
- [ ] **[Game Target, Completed by deavers]:** **Plants vs. Zombies GOTY (`PlantsVsZombies.exe`)**: Build AOB injection scripts for Infinite Sun (`+0x5560`), Instant Seed Recharge, Immortal Plants, and Lua Speedhack ([`PvZ.CT`](./Game_Hacking/PvZ.CT)).
- [ ] **[Game Target]:** **Castle Crashers**: Locate character XP/Level structs, Gold, stat bars, and juggle gravity floats.
- [ ] **[Game Target]:** **Deponia / Peggle / Zuma / Insaniquarium**: Reverse Visionaire 2D inventory arrays, Peggle guide-line floats, and PopCap score multipliers.
- [ ] **[Game Target]:** **Capcom Arcade Stadium (Offline ROM Wrapper)**: Find emulated CPS-1/CPS-2 P1 health bars and invincibility timers inside wrapper memory.

---

### Tier `D-` : 90s Retro 2.5D/3D Engines & Binary Archive Headers | `Difficulty: 2.5-2.8 / 10` | `350 EXP/Quest`
* **Prerequisite:** Struct offsets and AOB code injection (`Tier E+`).
* **New Concept:** Fixed-point arithmetic (`16.16`), sector/actor linked lists (`mobj_t`, `edict_t`), and binary archive magic headers.

- [ ] **[Game Target]:** **DOOM + DOOM II (id Tech 1 / KEX Engine / GZDoom)**: Reverse `mobj_t` actor structs, 16.16 fixed-point coordinates, sector lighting, ammo pointers, and god-mode bitflags.
- [ ] **[Game Target]:** **POSTAL (Classic & Redux)**: Locate isometric coordinate vectors, weapon ammo arrays, and execution state flags.
- [ ] **[Game Target]:** **Duke Nukem 3D (EDuke32) / Blood: Fresh Supply / Quake I & II**: Inspect Build Engine sprite/sector static arrays, jetpack fuel, and `edict_t` structs.
- [ ] **[Software / Format Audit]:** **7-Zip (`7z.exe` / `7za.dll`)**: Trace how `7z.exe` parses the 32-byte `.7z` Signature Header (`37 7A BC AF 27 1C`), CRC32 checks, and LZMA2 streams.

---

### Tier `D` : Early 2000s 3D Arena Shooters, Shared Code & Bitwise Ciphers | `Difficulty: 2.9-3.2 / 10` | `400 EXP/Quest`
* **Prerequisite:** Auto Assembler code caves (`Tier E+`) and actor structs (`Tier D-`).
* **New Concept:** Shared engine code disambiguation (`cmp [rcx+offset], id`), early OOP hierarchies (`UObject`/`APawn`), and bitwise `ROL`/`ROR` + `XOR` loops.

- [ ] **[In-Repo Lab 06]:** Defeat the Shadow Dragon (`250,000 HP`) in [`lab06_shared_code.exe`](./Course_Solutions/Lab06_Shared_Code_Disambiguation/lab06_shared_code.cpp) with a `victim->factionId` (`[rcx+08]`) filter in `ApplySharedDamage()`.
- [ ] **[In-Repo Crackme 03]:** Reverse the `Rol8` + index-`XOR` loop in [`crackme03_xor_rol.exe`](./Crackmes_and_CTF/03_XOR_and_Rol_Cipher/crackme03_xor_rol.cpp) and write a Python `ROR8` decryptor for the 20-char rune.
- [ ] **[Game Target, Completed by deavers]:** **Unreal Tournament 99 (`UnrealTournament.exe`)**: Traverse `Engine.dll` `UObject`/`APawn` chains and write a shared-code damage filter ([`UnrealTournament_UT99.CT`](./Game_Hacking/UnrealTournament_UT99.CT)).
- [ ] **[Game Target]:** **Half-Life 1 / Counter-Strike 1.6 / Condition Zero (Offline Bots)**: Reverse GoldSrc `cl_entity_s` arrays, `cl_enginefunc_t`, recoil punch angles, and `FL_ONGROUND` flags.
- [ ] **[Game Target]:** **POSTAL 2 & Max Payne 1/2 & Serious Sam Classic**: Navigate UE2 `UPawn` inventory linked lists, cat-silencer counters, and MAX-FX bullet-time floats.
- [ ] **[Software Audit]:** **WinRAR (`rar.exe` / Shareware Evaluation Flow)**: Audit RAR5 `52 61 72 21 1A 07 01 00` header parsing and Win32 `DialogBoxParamW` evaluation flow.

---

### Tier `D+` : Classic 32-bit Open-World, Stealth & Strategy Engines | `Difficulty: 3.3-3.6 / 10` | `450 EXP/Quest`
* **Prerequisite:** Shared engine code filtering and OOP actor structs (`Tier D`).
* **New Concept:** Stealth visibility/acoustic float meters, static entity pools (`CPed`, `CVehicle`), 64-bit stud counters, and academic crackme CFGs.

- [ ] **[Game Target]:** **Splinter Cell: Chaos Theory**: Lock light-visibility (`0.0f`), acoustic noise float, and night-vision battery charge.
- [ ] **[Game Target]:** **Far Cry 1 (CryEngine 1) & GTA: Vice City / San Andreas (RenderWare)**: Inspect `CryGame.dll` stamina/recoil floats and RenderWare static `CPed` (`0xB6F5F0`) pools.
- [ ] **[Game Target]:** **SimCity 4 Deluxe / Evil Genius / SPORE**: Bypass SPORE Creature Editor complexity limit, lock SimCity treasury bonds, and Evil Genius loyalty bars.
- [ ] **[Game Target]:** **LEGO Star Wars / Batman / LOTR / Worlds**: Reverse TT Games Nu2x Engine 64-bit stud counters and Red Brick multiplier bitflags.
- [ ] **[Crackme Suite]:** **IOLI Crackme Suite (`crackme0x00` to `crackme0x09`)**: Solve all 10 academic x86 crackmes in Ghidra/IDA.

</details>

<details>
<summary><strong>Act III: Bytecode & Managed Realms (Tiers C- to C+)</strong></summary>

### Tier `C-` : 2D Indie Roguelikes, ReClass VMTs & Assembly Bomb Lab | `Difficulty: 3.7-4.0 / 10` | `520 EXP/Quest`
* **Prerequisite:** Entity pools and shared code hooks (`Act II`).
* **New Concept:** C++ polymorphism (`vptr` at `+0x00`), live class reconstruction in ReClass.NET, room-transition caches, and GameMaker/Cocos2d-x internals.

- [ ] **[In-Repo Lab 07]:** Open [`lab07_vtable_reclass.exe`](./Course_Solutions/Lab07_ReClass_and_VMT_Hooking/lab07_vtable_reclass.cpp) in ReClass.NET / Cheat Engine, map `AdventurerAccount`, and swap `vptr` (`+0x00`) to `GrandmasterAccount`.
- [ ] **[Game Target, Completed by deavers]:** **The Binding of Isaac: Repentance (`isaac-ng.exe`)**: Dissect `Entity_Player`, heart bitmasks, active item charges, and room-transition stat locks ([`isaac-ng.CT`](./Game_Hacking/isaac-ng.CT)).
- [ ] **[Game Target]:** **Geometry Dash (`GeometryDash.exe`)**: Reverse Cocos2d-x `PlayLayer::destroyPlayer` (noclip), `PlayerObject` gravity/speed floats, and `CCNode` trees.
- [ ] **[Game Target]:** **UBERMOSH Series / Chasm / Secrets of Grindea / Barony**: Lock Brain-Power meters, parry window timers, procedural map bitmasks, and Barony voxel stats.
- [ ] **[Game Target]:** **FTL / Undertale / Hotline Miami / Dead Cells**: Inspect GameMaker `data.win` via UndertaleModTool and Dead Cells HashLink bytecode.
- [ ] **[Systems Benchmark]:** **CMU CS:APP Binary `Bomb Lab` (`bomb`)**: Defuse all 6 x86_64 assembly phases in GDB/Ghidra.

---

### Tier `C` : Unity Mono, .NET CLR & Binary File Format Auditing | `Difficulty: 4.1-4.5 / 10` | `600 EXP/Quest`
* **Prerequisite:** ReClass structure mapping and VMTs (`Tier C-`).
* **New Concept:** Managed assemblies (`Assembly-CSharp.dll`), Cheat Engine Mono Dissector, dnSpyEx IL editing, and packed binary file forging.

- [ ] **[In-Repo Crackme 04]:** Disassemble [`crackme04_binary_license.exe`](./Crackmes_and_CTF/04_Struct_License_File/crackme04_binary_license.cpp) in Ghidra, reconstruct the 24-byte `BinaryLicenseHeader` struct, and forge `license.dat` with Python `struct.pack`.
- [ ] **[Game Target, Completed by deavers]:** **Streets of Rogue (`StreetsOfRogue_v98`)**: Use Mono Dissector to locate `Agent`, `InvDatabase`, and `Stat` classes, and hook EXP/Ammo/Money ([`StreetsOfRogue_v98.CT`](./Game_Hacking/StreetsOfRogue_v98.CT)).
- [ ] **[Game Target]:** **Punch Club 1 & 2 / Graveyard Keeper**: Decompile `Assembly-CSharp.dll` in dnSpyEx, bypass daily stat decay, and edit tech points.
- [ ] **[Game Target]:** **Enter the Gungeon / Broforce / Kingdom: Two Crowns / Moonlighter**: Inspect `PlayerController` & `HealthHaver`, dodge-roll i-frames, and coin/price thresholds.
- [ ] **[Game Target]:** **Slime Rancher 1 / Poly Bridge / Hollow Knight / Stardew Valley & Terraria**: Override hydraulic stress limits, Charm Notches, and JIT-scan `Terraria.Player::Update`.
- [ ] **[Software Audit]:** **.NET Crackmes & ILSpy / dnSpyEx CIL Patching**: Decompile a `.NET` binary, patch CIL (`brfalse` -> `brtrue`), and save the module.

---

### Tier `C+` : Advanced Unity Mono, Harmony Runtime Hooking & Crypto Vaults | `Difficulty: 4.6-4.9 / 10` | `680 EXP/Quest`
* **Prerequisite:** dnSpyEx decompilation and Mono Dissector (`Tier C`).
* **New Concept:** Custom C# BepInEx + Harmony plugins (`[HarmonyPrefix]` / `[HarmonyPostfix]`) and encrypted binary vault auditing.

- [ ] **[Toolcraft]:** Write a C# BepInEx + Harmony plugin that hooks a Unity Mono method with `[HarmonyPrefix]` and modifies its parameters at runtime.
- [ ] **[Game Target]:** **Lethal Company (Offline Solo / Local Host)**: Hook `PlayerControllerB` via Harmony for stamina, night-vision battery, and carry weight.
- [ ] **[Game Target]:** **Unturned (Offline Singleplayer) & Subnautica: Below Zero**: Navigate `SDG.Unturned` (`PlayerLife`, `UseableGun`) and Subnautica `OxygenManager` / `LiveMixin`.
- [ ] **[Game Target]:** **Shadowrun Returns / RimWorld / Kerbal Space Program 1 / ULTRAKILL**: Hook Action Points, RimWorld colonist mood/skills, and ULTRAKILL stamina/style.
- [ ] **[Software / Crypto Audit]:** **KeePass 2.x (`KDBX v4` Database Container)**: Audit the KDBX 4.0 binary header, Argon2d/AES-256 KDF parameters, and `ProtectedBinary` XOR protection.

</details>

<details>
<summary><strong>Act IV: AAA Engine Architecture (Tiers B- to B+)</strong></summary>

### Tier `B-` : Mature 32/64-bit Open-World Engines, 3D Math & SQLite VM | `Difficulty: 5.0-5.3 / 10` | `770 EXP/Quest`
* **Prerequisite:** ReClass VMTs (`Tier C-`) and external trainers (`Tier E`).
* **New Concept:** 3D vector/projection math (`Vec3`, Pitch/Yaw Euler angles, 4x4 `ViewProjectionMatrix` WorldToScreen), C++ RTTI, and SQLite VDBE bytecode.

- [ ] **[In-Repo Lab 08]:** Clear [`lab08_3d_w2s_simulator.exe`](./Course_Solutions/Lab08_3D_Math_and_WorldToScreen/lab08_3d_w2s_simulator.cpp) by computing 3D camera Pitch & Yaw Euler angles with [`w2s_math_lab.hpp`](./Tools_and_Scripts/02_3D_Math_and_W2S_Lib/w2s_math_lab.hpp).
- [ ] **[Game Target]:** **Skyrim Special Edition (`SkyrimSE.exe`)**: Reverse `PlayerCharacter` singleton, `ActorValueOwner` VMT, Papyrus VM hooks, and SKSE Address Library offsets.
- [ ] **[Game Target]:** **Mount & Blade: Warband / With Fire & Sword**: Locate party size limits, renown/morale pointers, troop XP tables, and combat speed floats.
- [ ] **[Game Target]:** **Dragon Age: Origins & II / Far Cry 2 & 3 / Xenus 2**: Reverse BioWare Eclipse party stats, Dunia weapon degradation/malaria timers, and perk bitflags.
- [ ] **[Game Target]:** **Fallout: New Vegas & S.T.A.L.K.E.R.: Call of Pripyat (`OpenXRay`)**: Inspect Gamebryo FormIDs, S.P.E.C.I.A.L. stats, and `CActor` dispersion floats.
- [ ] **[Software Audit]:** **SQLite3 Engine (`sqlite3.dll` / `.db`)**: Reverse the 100-byte header, B-Tree page layout, and trace `sqlite3VdbeExec()`.

---

### Tier `B` : Source Engine (Netvars/VMT), Unreal Engine 3 & Anti-Debugging | `Difficulty: 5.4-5.7 / 10` | `860 EXP/Quest`
* **Prerequisite:** 3D WorldToScreen math (`Tier B-`) and VMT pointers (`Tier C-`).
* **New Concept:** Source `CreateInterface` and Netvar dumping, `CreateMove` VMT hooking, UE3 `GObjects`/`GNames`, and bypassing user-mode anti-debugging (`PEB`, `0xCC` scans).

- [ ] **[In-Repo Crackme 05]:** Bypass `IsDebuggerPresent()`, `CheckRemoteDebuggerPresent()`, and the `0xCC` (`INT3`) scanner in [`crackme05_antidebug.exe`](./Crackmes_and_CTF/05_AntiDebug_Sentinel/crackme05_antidebug.cpp) using Hardware Breakpoints (`DR0`-`DR3`), then reverse the FNV-1a key check.
- [ ] **[Game Target]:** **Counter-Strike: Source & Garry's Mod & Half-Life 2 (Offline Bots)**: Call `CreateInterface("VClientEntityList003")`, dump `DT_BasePlayer` Netvars, extract `[3][4]` bone matrices, and build an offline DX9 ImGui overlay.
- [ ] **[Game Target]:** **Spec Ops: The Line / A Story About My Uncle / Alien Swarm**: Scan UE3 `GObjects` & `GNames`, override grapple impulse vectors, and lock squad ammo.
- [ ] **[Game Target]:** **Injustice: Gods Among Us / Borderlands 2 / Dishonored 1**: Extract 2.5D fighting hitbox/hurtbox bounds, Super Meter gauges, and Blink distance limiters.
- [ ] **[Software / Network Audit]:** **PuTTY & WinSCP (`putty.exe`)**: Locate in-memory SSH session structures, audit PPKv3 KDF parsing, and inspect cleartext buffers prior to encryption.

---

### Tier `B+` : Modern AAA x64 Proprietary Engines, Internal DLLs & Telemetry | `Difficulty: 5.8-6.1 / 10` | `960 EXP/Quest`
* **Prerequisite:** Source/UE3 interfaces and VMT hooking (`Tier B`).
* **New Concept:** Internal C++ DLL injection (`DllMain`), calling unexported functions via RVA pointers, MinHook trampoline hooks, and shared-memory telemetry.

- [ ] **[In-Repo Lab 09]:** Inject [`internal_hook_lab09.dll`](./Tools_and_Scripts/03_Internal_DLL_Skeleton/dllmain_internal_hook.cpp) into [`lab09_internal_hook_target.exe`](./Course_Solutions/Lab09_Internal_DLL_and_Hooks/lab09_internal_hook_target.cpp) to invoke `Engine_SpawnMythicChest(0x1337BEEF)`.
- [ ] **[Game Target]:** **Euro Truck Simulator 2 & Assetto Corsa & GRID 2**: Reverse economy/damage floats, remove speed limiters, and read live shared-memory telemetry (`scs-telemetry.dll` / `acpmf_physics`).
- [ ] **[Game Target]:** **Grand Theft Auto V Legacy (Offline Story Mode)**: Traverse RAGE `CPedFactory` (`WorldPtr`) and `CReplayInterface` entity lists, and study `scrNativeCallContext`.
- [ ] **[Game Target]:** **Just Cause 2 & 3 / Dying Light / Metro 2033 & Exodus / South Park: FBW**: Modify grappling hook strength, parkour stamina, gas mask filter timers, and grid range.
- [ ] **[Game Target]:** **HITMAN 2 (Glacier 2) / The Witcher 3 / Cyberpunk 2077 (REDengine)**: Dissect `ZHitman5` / `ZActor` RTTI classes, suspicion timers, and DX12/Vulkan overlay hooks.
- [ ] **[Software / Codec Audit]:** **VLC Media Player & FFmpeg (`libavcodec` / `libavformat`)**: Audit MP4/MKV `moov`/`trak` container parsers and SIMD (`AVX2`) decode buffers.

</details>

<details>
<summary><strong>Act V: Modern Reflection & Native Transpilation (Tiers A- to A+)</strong></summary>

### Tier `A-` : Unreal Engine 4 & 5 (`GWorld`, `FNamePool` & SDK Dumping) | `Difficulty: 6.2-6.5 / 10` | `1,100 EXP/Quest`
* **Prerequisite:** Internal DLL injection and 64-bit RTTI structs (`Tier B+`).
* **New Concept:** Unreal Engine 4/5 reflection (`UObject`, `UStruct`, `UFunction`, `ProcessEvent`), `FNamePool` tables, and Dumper-7 C++ SDK generation.

- [ ] **[Toolcraft]:** Dump a full UE4/UE5 C++ SDK using Dumper-7 and walk `GWorld -> PersistentLevel -> Actors` from an injected DLL.
- [ ] **[Game Target]:** **KovaaK's (Offline Aim Trainer)**: Traverse `UWorld -> PersistentLevel -> Actors` to locate bot capsules and hook `UObject::ProcessEvent`.
- [ ] **[Game Target]:** **Escape the Backrooms & Breathedge**: Freeze sanity decay, map `FNamePool` entities, and lock oxygen in Breathedge.
- [ ] **[Game Target]:** **Manor Lords & Palworld (Offline Singleplayer)**: Traverse UE5 `GWorld` actor arrays, Pal capture formulas, and regional wealth.
- [ ] **[Game Target]:** **The Outlast Trials / PEAK / Lies of P / Deep Rock Galactic (Solo)**: Reverse night-vision battery structs, climbing stamina, and parry window frames.
- [ ] **[Software / OS Internals]:** **Sysinternals Suite (`Procmon64.exe` / `System Informer`)**: Reverse how user-mode monitors call `ntdll.dll` (`NtQuerySystemInformation`, `NtQueryObject`).

---

### Tier `A` : Unity IL2CPP & Custom Stack VMs | `Difficulty: 6.6-6.9 / 10` | `1,250 EXP/Quest`
* **Prerequisite:** Unity Mono (`Tier C`) and native x64 disassembly (`Tier B+`).
* **New Concept:** Reversing Unity IL2CPP (`GameAssembly.dll` + `global-metadata.dat` via Il2CppDumper), MinHook native hooks, and custom stack VM disassembly.

- [ ] **[In-Repo Crackme 06]:** Reverse `ExecuteVirtualMachine()` and `g_BytecodeProgram[]` in [`crackme06_bytecode_vm.exe`](./Crackmes_and_CTF/06_Custom_Stack_VM/crackme06_bytecode_vm.cpp) using [`crackme_solvers_and_z3_lab.py`](./Tools_and_Scripts/04_Python_RE_Toolkit/crackme_solvers_and_z3_lab.py).
- [ ] **[Game Target]:** **Aimlabs (Offline Local Tasks)**: Run Il2CppDumper on `GameAssembly.dll` + `global-metadata.dat`, import `script.json` into Ghidra, and reverse spawn state machines.
- [ ] **[Game Target]:** **Slime Rancher 2 & RV There Yet?**: Reconstruct stripped IL2CPP classes and hook `PlayerState` / `Vacpack` methods via MelonLoader or MinHook.
- [ ] **[Game Target]:** **Risk of Rain 2 / Sons of the Forest / Dyson Sphere Program / SPT-AKI**: Hook `CharacterBody::RecalculateStats` and inspect skeletal bone trees.
- [ ] **[Software / Protocol Audit]:** **Wireshark (`libwireshark.dll`)**: Reverse dissector registration tables and write a custom Lua/C packet dissector for a local game protocol.

---

### Tier `A+` : Hybrid C++/Lua Engines, Code Integrity Guards & Packers | `Difficulty: 7.0-7.3 / 10` | `1,400 EXP/Quest`
* **Prerequisite:** Native hooks (`Tier A`) and VMT redirection (`Tier C-`).
* **New Concept:** Bridging native C++ with embedded Lua/LuaJIT VMs (`lua_State*`), bypassing `.text` CRC32 guards + XOR-encrypted RAM, and manual UPX unpacking (OEP + Scylla IAT).

- [ ] **[In-Repo Lab 10, BOSS]:** Defeat the Archon of Silicon (`1,000,000 HP`) in [`lab10_integrity_boss.exe`](./Course_Solutions/Lab10_Integrity_and_AntiTamper_Boss/lab10_integrity_boss.cpp) without tripping the `.text` integrity guard (redirect `g_CombatDispatcher` or compute `g_EncryptedHeroAttack ^ g_XorCookie`).
- [ ] **[Game Target]:** **PAYDAY 2 (Offline Solo)**: Reverse how SuperBLT hooks `lua_call` / `luaL_loadbuffer` inside `payday2_win32_release.exe` (`Diesel 2.0` + `LuaJIT`).
- [ ] **[Game Target]:** **Don't Starve Together (Offline World) & Starbound**: Hook embedded `lua_State*` to inspect `ThePlayer.components.health` and reverse `WorldClient`.
- [ ] **[Game Target]:** **Civilization VI / Total War: SHOGUN 2 / Surviving Mars**: Reverse Fog of War (`MapVisibility`) bitmasks and treasury pointers.
- [ ] **[Game Target]:** **SAO: Hollow Realization / Dragon Age: Inquisition / Baldur's Gate 3**: Reverse PhyreEngine SP/Burst layouts, Frostbite 3 `TypeInfo`, and BG3 ECS pools.
- [ ] **[Software / Unpacking Lab]:** **UPX Packed Binary (`upx -9`)**: Pack a C++ lab with UPX, measure `>7.5` entropy in [`pe_and_aob_scanner.py`](./Tools_and_Scripts/04_Python_RE_Toolkit/pe_and_aob_scanner.py), trace to OEP in x64dbg, and rebuild IAT with Scylla.

</details>

<details>
<summary><strong>Act VI: Elite Systems, DOD & Console Emulation (Tiers S- to SS+)</strong></summary>

### Tier `S-` : Soulslike Proprietary Engines, Havok Physics & Param Tables | `Difficulty: 7.4-7.6 / 10` | `1,600 EXP/Quest`
* **Prerequisite:** Internal hooks, DX12 overlays, and RTTI hierarchies (`Act V`).
* **New Concept:** Animation event state machines (i-frames, parry windows), Havok character controllers, and memory-mapped `Param` regulation tables.

- [ ] **[Game Target]:** **Dark Souls III & Sekiro (Strictly Offline)**: Traverse `WorldChrMan`, inspect i-frame flags, lock posture bars, and patch in-memory `Param` tables.
- [ ] **[Game Target]:** **Elden Ring + Shadow of the Erdtree (Strictly Offline / EAC Disabled)**: Navigate Dantelion 2 `CSChrIns` hierarchies, `SpEffect` IDs, Poise floats, and build a DX12 hitbox viewer.
- [ ] **[Game Target]:** **Armored Core VI & Monster Hunter: World (Offline Solo)**: Reverse EN generator delays, ACS stagger gauges, and MT Framework part thresholds.
- [ ] **[Software / Engine Audit]:** **Blender (`.blend` DNA Parser) & Godot Engine (`ClassDB`)**: Reverse serialized C struct definitions in `.blend` `SDNA` blocks and Godot method bindings.

---

### Tier `S` : Data-Oriented Design (DOD), Custom Allocators, O-LLVM & MBA | `Difficulty: 7.7-7.9 / 10` | `1,800 EXP/Quest`
* **Prerequisite:** Custom VMs (`Tier A`) and ECS layouts (`Tier A+`).
* **New Concept:** Structure of Arrays (SoA) slab allocators, cellular automata grids, O-LLVM Control-Flow Flattening (CFF), and Mixed Boolean-Arithmetic (MBA).

- [ ] **[In-Repo Crackme 07]:** Simplify the MBA identities (`MBA_Add`, `MBA_Xor`) and trace the flattened `while(state)` dispatcher in [`crackme07_cff_mba.exe`](./Crackmes_and_CTF/07_Control_Flow_Maze_and_MBA/crackme07_cff_mba.cpp).
- [ ] **[Game Target]:** **Factorio & Noita**: Reverse Factorio slab allocators and belt math, and Noita's `FallingEverything` cellular automata grid.
- [ ] **[Game Target]:** **Teardown / Dwarf Fortress (`DFHack`) / Mount & Blade II: Bannerlord**: Inspect 3D voxel octrees, entity vectors, and native-to-managed P/Invoke bridges.
- [ ] **[Software / Runtime Audit]:** **PyInstaller / Electron (`app.asar` & V8 Snapshots)**: Extract CArchive `.pyc` code objects, repair magic headers, and inspect V8 `.jsc` snapshots.

---

### Tier `S+` : Console Emulators, Big-Endian Memory & Cross-Arch JIT | `Difficulty: 8.0-8.2 / 10` | `2,000 EXP/Quest`
* **Prerequisite:** x86_64 assembly and custom VMs (`Tier A`).
* **New Concept:** Reversing non-x86 guest CPU architectures (PowerPC Big-Endian, Switch ARM64, PS3 Cell, PS2 MIPS) inside x64 emulators.

- [ ] **[Emulator Target]:** **Zelda: Breath of the Wild (Cemu)**: Register Big-Endian types in Cheat Engine, resolve Cemu's `memory_base`, and patch PowerPC instructions.
- [ ] **[Emulator Target]:** **Zelda: Tears of the Kingdom (Ryujinx / Sudachi)**: Analyze Switch `main` NSO binaries, ARM64 (`AArch64`) instructions, and Ultrahand physics.
- [ ] **[Emulator Target]:** **Persona 5 / Demon's Souls (RPCS3) & Bloodborne (shadPS4) & Shadow of the Colossus (PCSX2)**: Navigate RPCS3 `0x300000000` mappings, shadPS4 `.sprx` modules, and MIPS assembly.
- [ ] **[Emulator Core Audit]:** **QEMU / Unicorn Engine (`TCG`)**: Trace how QEMU lifts guest ARM64/MIPS basic blocks into host `x86_64` JIT code.

---

### Tier `SS-` : JVM Native Interface (JNI/JVMTI), Protocol Crypto & OpenSSL | `Difficulty: 8.3-8.5 / 10` | `2,250 EXP/Quest`
* **Prerequisite:** Internal DLLs (`Tier B+`) and bitwise crypto (`Tier D`).
* **New Concept:** Attaching to the JVM from native C++ (`JNI`/`JVMTI`), reversing binary network protocol encryption (Blowfish/RSA/XOR), and identifying crypto primitives in stripped binaries.

- [ ] **[Protocol Lab]:** **Lineage 2 Chronicle 2 (`L2.exe` & Study Server)**: Reverse packet serialization opcodes (Blowfish + RSA login, XOR game stream) and match [`deavers/L2C2-Study-Server`](https://github.com/deavers/L2C2-Study-Server).
- [ ] **[Engine & Replay Lab]:** **osu! (Offline Client / `osu!framework`)**: Reverse `.osr` LZMA replay binary structures, cursor smoothing math, and mixed-mode `.NET` assemblies.
- [ ] **[JVM Target]:** **Minecraft: Java Edition (Offline Singleplayer)**: Inject a C++ DLL attaching via `JNI_GetCreatedJavaVMs` and `JVMTI` to inspect runtime classes.
- [ ] **[Crypto Library Audit]:** **OpenSSL (`libcrypto`) & `libsodium`**: Locate AES S-Boxes / AES-NI (`aesenc`), SHA-256 constants (`0x6a09e667`), and ChaCha20 quarter-rounds in stripped binaries.

---

### Tier `SS` : Procedural Engines, Custom Packers & Legacy Ring-3 DRM | `Difficulty: 8.6-8.8 / 10` | `2,500 EXP/Quest`
* **Prerequisite:** UPX unpacking (`Tier A+`) and stream ciphers (`Tier SS-`).
* **New Concept:** Custom reflective PE/ELF loaders, ChaCha20 encrypted stubs (entropy ~7.99), and IAT rebuilding.

- [ ] **[Packer Lab]:** **Custom ELF64 / PE64 ChaCha20 Packer & Reflective Loader**: Reverse an encrypted packer stub (`memfd_create` / `VirtualAlloc`) from [`deavers/lowlevel-re-and-exploitation`](https://github.com/deavers/lowlevel-re-and-exploitation) and write a Python unpacker.
- [ ] **[Game Target]:** **No Man's Sky (Offline Mode)**: Reverse procedural seed hashes, voxel terrain noise functions, and packed binary saves.
- [ ] **[Legacy DRM Study]:** **Vintage Offline Games (SecuROM / SafeDisc)**: Locate obfuscated OEP tail jumps, dump memory with Scylla, and repair import thunks.
- [ ] **[CTF Benchmark]:** **Mandiant FLARE-On CTF Challenges (Stages 1 to 5)**: Solve multi-layered PE, shellcode, and .NET challenges from the FLARE-On archive.

---

### Tier `SS+` : Commercial Virtualizers (VMProtect / Themida) & Arxan Guards | `Difficulty: 8.9-9.1 / 10` | `2,800 EXP/Quest`
* **Prerequisite:** Custom Stack VMs (`Tier A`), O-LLVM/MBA (`Tier S`), and integrity guards (`Lab 10`).
* **New Concept:** Tracing `VM_Enter` and Virtual Instruction Pointers (`VIP`) in commercial virtualizers, and stealth VMT/HWBP hooks around checksum threads.

- [ ] **[Integrity Guard Study]:** **Red Dead Redemption 2 & Need for Speed (Offline Checksum Study)**: Analyze `.text` integrity threads and implement stealth VMT or `DR0`-`DR3` hooks.
- [ ] **[Virtualizer Lab 1]:** **CrackMe Protected with VMProtect v2/v3**: Trace `VM_Enter`, log `VIP` handler dispatches across `.vmp0`/`.vmp1`, and identify virtualized Win32 exits.
- [ ] **[Virtualizer Lab 2]:** **CrackMe Protected with Themida / WinLicense**: Recover stolen OEP prologue bytes and unwrap obfuscated import thunks.

</details>

<details>
<summary><strong>Act VII: Pantheon of Silicon & Symbolic Execution (Tiers SSS- to SSS++)</strong></summary>

### Tier `SSS-` : Symbolic Execution (`Z3` / `angr`), Dynamic Taint & MBA Solvers | `Difficulty: 9.2-9.4 / 10` | `3,200 EXP/Quest`
* **Prerequisite:** O-LLVM Control-Flow Flattening & MBA (`Tier S`).
* **New Concept:** Automated SMT constraint solving with Z3, path exploration with `angr`, dynamic taint analysis with Triton, and automated CFG deflattening.

- [ ] **[In-Repo Crackme 08, FINAL DOJO BOSS]:** Model the 10 coupled algebraic/XOR equations of [`crackme08_z3_symbolic.exe`](./Crackmes_and_CTF/08_Symbolic_Execution_Vault/crackme08_z3_symbolic.cpp) in Python Z3 (or run [`crackme_solvers_and_z3_lab.py`](./Tools_and_Scripts/04_Python_RE_Toolkit/crackme_solvers_and_z3_lab.py)) to synthesize the 8-byte key.
- [ ] **[Toolcraft]:** Write a Ghidra / Binary Ninja Python script or Miasm symbolic deflattener to restore O-LLVM flattened CFGs.
- [ ] **[MBA Solver Lab]:** Use Z3, Arybo, or GAMBA to simplify polynomial Mixed Boolean-Arithmetic expressions.
- [ ] **[Automated Solver]:** **Automated CrackMe & Bomb-Lab Solver (`angr` & `AFL++`)**: Define symbolic bitvectors (`claripy.BVS`), prune paths, and solve multi-stage constraints.

---

### Tier `SSS` : Ring-0 Kernel Drivers, Hypervisor EPT & QEMU/KVM VMI | `Difficulty: 9.5-9.7 / 10` | `3,600 EXP/Quest`
* **Prerequisite:** OS internals (`Tier A-`) and anti-debug (`Tier B`).
* **New Concept:** Out-of-VM memory introspection (walking x64 `CR3 -> PML4 -> PDPT -> PD -> PT`), Ring-0 WDK drivers, and Intel VT-x / AMD-V EPT shadow page hooking.

- [ ] **[Thesis & VMI Lab]:** **QEMU/KVM Virtual Machine Memory Introspection (Linux Host -> Guest)**: Read guest process virtual memory from the host by walking x64 CR3 page tables (`memflow` / `libvmi`).
- [ ] **[Ring-0 Driver Lab]:** **Custom Windows Kernel Driver (`WDK`) in a Test-Signing VM**: Implement `IoCreateDevice`, `IOCTL`, `MmCopyVirtualMemory`, and `EPROCESS` walking.
- [ ] **[Anti-Debug Master Lab]:** **ScyllaHide / TitanHide Testbed**: Bypass `NtQueryInformationProcess`, TLS callback traps, `RDTSC` timing deltas, and `ThreadHideFromDebugger`.
- [ ] **[Hypervisor Lab]:** **Tiny VT-x / AMD-V EPT Shadow Page Hooking**: Split Execute-Only vs Read/Write views on a physical page.

---

### Tier `SSS+` : Full Matching Decompilation & 64-bit Planetary Engines | `Difficulty: 9.8-9.9 / 10` | `4,200 EXP/Quest`
* **Prerequisite:** C++ compiler codegen and engine architecture (`Acts IV-VI`).
* **New Concept:** Byte-for-byte matching C/C++ decompilation and custom Ghidra SLEIGH processor modules.

- [ ] **[Matching Decomp]:** **Matching Decompilation (`decomp.me` / DevilutionX / SM64 / Zelda OoT)**: Match a raw assembly function byte-for-byte in C/C++.
- [ ] **[Engine Reimplementation]:** **OpenMW / OpenRCT2 / OpenXRay**: Reverse proprietary `.NIF`/`.ESM`/`.DAT` formats and physics state machines into C++.
- [ ] **[Planetary Engine Study]:** **Star Citizen (Offline Arena Commander)**: Analyze 64-bit `double` planetary world coordinates and nested Local Physics Grids.
- [ ] **[Decompiler Dev]:** **Ghidra Custom SLEIGH Processor Module**: Author a `.slaspec` specification for an undocumented bytecode or retro CPU.

---

### Tier `SSS++` : Demigod of Silicon (LLVM Lifters, Hardware Crypto & Glitching) | `Difficulty: 10.0 / 10` | `5,000 EXP/Quest`
* **Prerequisite:** All previous 28 tiers.
* **New Concept:** Lifting obfuscated machine code into LLVM IR (`Remill`/`McSema`), GPU shader bytecode decompilation, and hardware fault injection.

- [ ] **[LLVM Binary Lifter]:** **Automated VM / Obfuscated Binary Lifter (`Remill` / `McSema`)**: Lift a virtualized function to LLVM IR, run `opt -O3` simplification, and recompile to clean x86_64.
- [ ] **[Hardware & BootROM Lab]:** **Silicon/Firmware Glitching & BootROM RE (ESP32-S3 / ARM Cortex-M)**: Dump SPI/UART/JTAG firmware ([`deavers/iot-hardware-arsenal`](https://github.com/deavers/iot-hardware-arsenal)) and study voltage fault injection.
- [ ] **[Arcade Crypto Security]:** **Arcade Hardware Dongle & Board Emulation (Sega Lindbergh / Taito Type X)**: Reverse USB security dongles, JVS I/O boards, and EEPROM handshakes.
- [ ] **[GPU Shader RE]:** **Custom Graphics Wrapper (`d3d11.dll` / `dxgi.dll` Proxy) & Shader Decompiler**: Intercept compiled HLSL `DXBC`/`DXIL` or `SPIR-V` shaders and extract constant buffers.

</details>

---

<!-- TOP100_GAMES_START -->
## Top 200 Offline Games for Reverse Engineering (`#001` to `#200`)

Sorted by difficulty from `0.5 / 10` to `9.8 / 10`, with each target's engine, RPG tier, and memory structures to inspect. Use the [interactive web app](https://deavers.github.io/re-dojo/) for instant search and engine filters.

<details>
<summary><strong>Expand full Top 200 Games table (#001 to #200)</strong></summary>

| # | Game Title | Engine & Architecture | Tier | Difficulty | What to Search & Reverse |
| :-: | :--- | :--- | :-: | :-: | :--- |
| **001** | **Cookie Clicker** | JS / Electron Wrapper (x64) | **F+** | `0.5 / 10` | IEEE-754 Double (`8 Bytes`) cookie counter (`Game.cookies`), CPS multipliers, plaintext/Base64 save state, and Golden Cookie spawn timers. |
| **002** | **Clicker Heroes** | Unity / ActionScript Wrapper | **F+** | `0.6 / 10` | Double / BigNumber gold counter, boss HP floats, 30-second boss fight countdown timer, and Cheat Engine Speedhack tick acceleration. |
| **003** | **AdVenture Capitalist** | Unity Engine Mono (x86/x64) | **F+** | `0.7 / 10` | Double cash balance, Angel Investor count, business revenue multiplier floats, and offline profit timer deltas. |
| **004** | **Plague Inc: Evolved** | Unity Engine Mono (x64) | **F+** | `0.9 / 10` | 4-byte integer DNA Points counter, infectivity/severity/lethality floats, and Cure research progress freeze (`0.0f`). |
| **005** | **Plants vs. Zombies: Fusion / Mods** | Unity / PopCap Hybrid | **E--** | `1.1 / 10` | Sun counter, instant seed packet cooldown timer reset, and projectile damage/ID overrides in memory. |
| **006** | **Bloons TD 6 (Offline Sandbox)** | Unity IL2CPP / Mono | **E--** | `1.2 / 10` | In-round Cash (Double/Float), shield/lives counter, tower XP values, and ability cooldown timer freeze. |
| **007** | **Windows Minesweeper (winmine.exe)** | Native Win32 C (x86) | **E-** | `1.3 / 10` | Static 2D minefield byte array at `0x01005340` (`0x8F` = mine, `0x0F` = safe tile), 1-second timer freeze, and direct win-function call. |
| **008** | **3D Pinball: Space Cadet** | Native Win32 C (x86) | **E-** | `1.4 / 10` | 4-byte Score counter, remaining balls (`Balls Left`), plunger spring impulse float, and Tilt penalty flag patch. |
| **009** | **DX-Ball 2 & Ricochet Infinity** | Native Win32 C++ (x86) | **E-** | `1.5 / 10` | Extra lives counter, paddle width float, ball velocity vector, and power-up drop bitflags. |
| **010** | **Chicken Invaders 4 & 5** | Custom Win32 OpenGL C++ (x86) | **E-** | `1.6 / 10` | Weapon overheat gauge float (`0.0f`), Firepower upgrade level, lives, and missile stock counters. |
| **011** | **AssaultCube** | Cube Engine (x86 Open-Source C++) | **E** | `1.7 / 10` | Classic beginner benchmark: static `LocalPlayer` (`0x50F4F4`), `EntityList`, HP/Armor/Ammo, recoil instructions, 4x4 `ViewMatrix`, and Pitch/Yaw angles. |
| **012** | **Aim Hero** | Unity Engine (x86/x64) | **E** | `1.8 / 10` | Target sphere 3D coordinates `(X, Y, Z)` (Floats), target lifetime timers, camera `ViewMatrix`, and Pitch/Yaw Euler aim angles. |
| **013** | **Worms Armageddon & World Party** | Team17 2D Engine (x86 C++) | **E** | `1.8 / 10` | Worm health array, infinite Banana Bombs / Holy Hand Grenades, wind direction/strength floats, and turn countdown timer. |
| **014** | **CS2D & Soldat (Offline Bots)** | BlitzMax / Custom Delphi 2D | **E** | `1.9 / 10` | 2D player coordinates `(X, Y)`, HP, cash, jetpack fuel float in Soldat, and zero weapon spread/recoil. |
| **015** | **Quake III Arena (ioquake3)** | id Tech 3 (x86/x64 C) | **E** | `1.9 / 10` | `centity_t` & `clientInfo_t` struct arrays, velocity vectors for strafe/bunnyhop physics, and OpenGL `wglSwapBuffers` overlay hook. |
| **016** | **Serious Sam: The First & Second Encounter** | Serious Engine 1 (`Engine.dll` x86) | **E** | `2.0 / 10` | Health, Armor, Cannonball/Serious Bomb ammo counters, movement speed float, and gravity modifiers in `Engine.dll`. |
| **017** | **SuperTuxKart** | Antarctica Engine (C++) | **E** | `2.0 / 10` | Nitro energy reserve float, kart mass/acceleration physics struct, lap counter, and race timer. |
| **018** | **Bejeweled 3 & Feeding Frenzy 2** | PopCap Framework (x86 C++) | **E+** | `2.1 / 10` | Score counter, level timer freeze, and player fish size scale float (`Scale`) in Feeding Frenzy to eat sharks immediately. |
| **019** | **Plants vs. Zombies GOTY** | PopCap Framework (x86 C++) | **E+** | `2.1 / 10` | Pointer chain `LawnApp -> Board -> Sun` (`+0x5560` / `+0x5578`), seed slot recharge timers, projectile ID swapping (pea -> cob cannon), and Crazy Dave coins. |
| **020** | **Castle Crashers** | The Behemoth 2D C++ Engine (x86) | **E+** | `2.2 / 10` | Character stat struct (`XP`, `Level`, `Gold`, `Strength`, `Magic`, `Defense`, `Agility`), sandwich/potion quantities, and aerial juggle gravity. |
| **021** | **Neighbours from Hell 1 & 2** | JoWooD 2D Engine (x86 C++) | **E+** | `2.2 / 10` | Neighbor anger meter percentage, Woody stealth invisibility flag when sharing a room, and inventory item array. |
| **022** | **Peggle Deluxe & Zuma Deluxe** | PopCap Framework (x86 C++) | **E+** | `2.2 / 10` | Ball counter, aim-guide trajectory line length float, rolling ball linked list in Zuma, and frog rotation angle. |
| **023** | **Alien Shooter 1 & 2 / Zombie Shooter** | Sigma Team 2D Isometric C++ (x86) | **E+** | `2.3 / 10` | Cash, HP, Armor, ammo pools, implant durability, and character attribute structs (`Accuracy`, `Speed`, `Strength`). |
| **024** | **Angry Birds Classic (PC)** | Box2D + Lua C++ Wrapper (x86) | **E+** | `2.3 / 10` | Box2D slingshot impulse multiplier, world gravity vector, remaining bird counter, and Lua level unlock tables. |
| **025** | **Braid & Super Meat Boy** | Custom 2D C++ Engines (x86) | **E+** | `2.4 / 10` | Time-rewind ring buffer frames in Braid, and horizontal acceleration / jump velocity vectors in Super Meat Boy. |
| **026** | **Limbo & Inside** | Playdead Custom C++/C# Engine | **E+** | `2.4 / 10` | Player `(X, Y)` world coordinates, gravity/jump vectors, and disabling hazard death trigger callbacks. |
| **027** | **Papers, Please** | OpenFL / NME (x86/x64) | **E+** | `2.4 / 10` | Family savings balance, Citations counter (freeze at `0` to prevent penalties), workday clock timer, and heat/food status flags. |
| **028** | **DOOM (1993) + DOOM II** | id Tech 1 / KEX Engine (C/C++) | **D-** | `2.5 / 10` | `mobj_t` actor structs, `16.16` fixed-point coordinates & momentum, invulnerability bitflags, and ammo/armor pointers. |
| **029** | **Return to Castle Wolfenstein** | id Tech 3 (`WolfSP.exe` x86 C) | **D-** | `2.5 / 10` | `gentity_t` actor structs, health, armor, stamina float, Venom gun overheat timer, and secret gold bars. |
| **030** | **Duke Nukem 3D (EDuke32)** | Build Engine (C/C++) | **D-** | `2.6 / 10` | Static `sprite[]`, `wall[]`, and `sector[]` arrays, Jetpack fuel timer, Steroids duration, and weapon ammo tables. |
| **031** | **Medal of Honor: Allied Assault** | id Tech 3 + F.A.K.K.2 (x86) | **D-** | `2.6 / 10` | Health, ammo counters, weapon recoil suppression, and reading enemy coordinates from the entity array. |
| **032** | **Painkiller: Black Edition** | PAIN Engine (x86 C++ & Lua) | **D-** | `2.7 / 10` | Soul counter for Demon Morph (`66 Souls`), gold for Black Tarot cards, Stakegun ammo, and Havok ragdoll impulses. |
| **033** | **Wolfenstein 3D & Quake II** | Wolf3D Raycaster & id Tech 2 | **D-** | `2.7 / 10` | 64x64 tile map grid in RAM (secret push-walls), `edict_t` entity structs in Quake II, and QuakeC VM stack. |
| **034** | **Age of Empires II (HD / Definitive)** | Genie Engine (C++) | **D-** | `2.8 / 10` | Player resource float array (`Food`, `Wood`, `Gold`, `Stone`), Population Cap limit, and instant building construction hook. |
| **035** | **Command & Conquer: Red Alert 2 & Generals** | Westwood 2D / SAGE 3D Engine (x86) | **D-** | `2.8 / 10` | Credits balance, base Power grid capacity, Map Shroud (Fog of War) reveal flag, and instant unit production hook. |
| **036** | **StarCraft: Brood War** | Blizzard Storm 2D Engine (x86) | **D-** | `2.8 / 10` | Minerals, Vespene Gas, Psi/Supply cap, `CUnit` doubly-linked entity list, and unit HP/Shield fixed-point values. |
| **037** | **Gothic I & Gothic II: Night of the Raven** | Piranha Bytes ZenGin (`Gothic2.exe` x86) | **D** | `2.9 / 10` | `oCNpc` player class: Learning Points (`LP`), Strength, Dexterity, Mana, Magic Circle level, and Gold ore/coins. |
| **038** | **Unreal Tournament 99 GOTY** | Unreal Engine 1 (x86 C++) | **D** | `2.9 / 10` | `UObject -> AActor -> APawn` hierarchy in `Engine.dll`, shared damage instruction filter (Player God Mode + Bot One-Hit Kill). |
| **039** | **Counter-Strike 1.6 (Offline Bots)** | GoldSrc Engine (x86 C++) | **D** | `3.0 / 10` | Bot bone coordinates, recoil `punchangle` vectors, `$16000` cash, FOV float, and OpenGL `glBegin` model rendering hook. |
| **040** | **Deus Ex (2000 GOTY)** | Unreal Engine 1 (`DeusEx.dll` x86) | **D** | `3.0 / 10` | Bioelectric energy float for augmentations, Skill Points, lockpicks, multitools, weapon accuracy, and credits. |
| **041** | **Half-Life 1 (1998)** | GoldSrc Engine (`hw.dll` / `client.dll`) | **D** | `3.0 / 10` | `cl_entity_s` entity array, `cl_enginefunc_t` engine pointer table, HEV suit armor, and `FL_ONGROUND` bunnyhop bitflag. |
| **042** | **The Elder Scrolls III: Morrowind** | NetImmerse / Gamebryo (x86 C++) | **D** | `3.0 / 10` | `MACP` player actor struct: Health, Magicka, Fatigue (controls hit/cast success probability!), attributes, and Gold. |
| **043** | **Hitman: Codename 47 / Silent Assassin / Blood Money** | IO Glacier 1 Engine (x86 C++) | **D** | `3.1 / 10` | Agent 47 health, weapon upgrade money balance, suspicion/noise meter, and locking the `Silent Assassin` rating flag. |
| **044** | **Max Payne 1 & Max Payne 2** | MAX-FX Engine (x86 C++) | **D** | `3.1 / 10` | Bullet Time hourglass float, Painkillers counter, projectile velocity vectors, and camera FOV. |
| **045** | **POSTAL 2** | Unreal Engine 2 (`Postal2.exe` x86) | **D** | `3.1 / 10` | `UPawn` inventory linked list, cat-silencer counter, health pipes, and NPC aggression AI state flags. |
| **046** | **System Shock 2 & Thief: Deadly Shadows** | Dark Engine / Modified UE2 (x86) | **D** | `3.1 / 10` | Cyber Modules, Psi Points, weapon degradation, Nanites, and the stealth visibility `Light Gem` float in Thief. |
| **047** | **Baldur's Gate I & II (Enhanced Edition)** | Infinity Engine (x86/x64 C++) | **D** | `3.2 / 10` | AD&D 2e character stats (`THAC0`, `Armor Class`, `HP`), spell memorization slots without resting, Gold, and party XP. |
| **048** | **Diablo II (Offline Singleplayer)** | Blizzard Custom 2D/Isometric C++ | **D** | `3.2 / 10` | `UnitAny` (`pPlayerUnit`) struct, fixed-point stats (HP/Mana shifted by `<< 8` bits), gold, stamina, and map seed. |
| **049** | **Fallout 1 & Fallout 2** | Interplay 2D Isometric Engine (x86) | **D** | `3.2 / 10` | Turn-based combat Action Points (`AP`), S.P.E.C.I.A.L. stat block, Skill Points, carry weight limit, and Bottle Caps. |
| **050** | **Warcraft III (Classic Offline)** | Blizzard Storm / JASS VM (C++) | **D** | `3.2 / 10` | Gold, Lumber, Food cap, Hero ability cooldown timers, unit structs in `Game.dll`, and the JASS scripting VM. |
| **051** | **F.E.A.R. (First Encounter Assault Recon)** | LithTech Jupiter EX Engine (x86 C++) | **D+** | `3.3 / 10` | Slow-Mo Reflexes charge float, Medkit/Reflex boosters, armor, and Penetrator / Type-7 particle weapon ammo. |
| **052** | **Far Cry 1 (2004)** | CryEngine 1 (`CryGame.dll` C++/Lua) | **D+** | `3.3 / 10` | Stamina, sniper breath-hold float, binocular tagging distance limit, weapon recoil vectors, and CryEngine 1 entity tables. |
| **053** | **Splinter Cell: Chaos Theory** | Lead Engine (Modified UE2.5 x86) | **D+** | `3.3 / 10` | Light visibility meter float (`0.0f` = total darkness), acoustic footstep noise float, night-vision battery, and SC-20K ammo. |
| **054** | **Vampire: The Masquerade – Bloodlines** | Source Engine Early Branch (`vampire.dll`) | **D+** | `3.3 / 10` | Blood Pool reserve, XP points for Disciplines, Humanity/Masquerade counters, cash, and computer hacking bypass. |
| **055** | **GTA III & Bully: Scholarship Edition** | RenderWare / Gamebryo (x86 C++) | **D+** | `3.4 / 10` | `CPed` pool in GTA III; cash, slingshot/firecrackers, Prefect `Trouble Meter`, and curfew clock freeze in Bully. |
| **056** | **GTA: Vice City & San Andreas (Original)** | RenderWare Engine (x86 C++) | **D+** | `3.4 / 10` | Static `CPed` (`0xB6F5F0`) and `CVehicle` pools, weapon slots, Wanted Level (`0–6`), vehicle gravity, and calling `CHud::SetHelpMessage`. |
| **057** | **Mafia: The City of Lost Heaven & Mafia II** | LS3D Engine & Illusion Engine (x86) | **D+** | `3.4 / 10` | Race car damage/timer patch in the iconic 'Fair Play' mission, Tommy Gun ammo, cash, and speed limiter removal. |
| **058** | **FlatOut 2 & Burnout Paradise** | Bugbear Engine & Criterion RenderWare | **D+** | `3.5 / 10` | Nitro gauge float, opponent chassis health in demolition derbies, cash, and driver ejection impulse vectors in stunts. |
| **059** | **LEGO Star Wars: The Complete Saga** | TT Games Nu2x Engine (x86 C++) | **D+** | `3.5 / 10` | 64-bit Studs counter, `True Jedi` meter threshold, and Red Brick score multiplier bitflags (`x2`, `x4`, `x6`, `x8`, `x10`). |
| **060** | **Need for Speed: Most Wanted (2005)** | EA EAGL Engine (x86 C++) | **D+** | `3.5 / 10` | `N2O` nitrous and `Speedbreaker` slow-motion floats, Bounty rating points, cash, and vehicle mass/torque multipliers. |
| **061** | **Prince of Persia: Sands of Time / Warrior Within** | Ubisoft Jade Engine (x86 C++) | **D+** | `3.5 / 10` | Sand Tanks counter (for time rewind), Eye of the Storm slow-motion charges, and Prince / Dahaka health. |
| **062** | **SPORE** | Maxis Custom C++ Engine (x86) | **D+** | `3.5 / 10` | DNA Points in Creature/Tribe stages, bypassing the `Complexity Meter` limit in the Creature Editor, and Space Stage ship energy. |
| **063** | **Devil May Cry 3 & 4 Special Edition** | MT Framework (x86/x64 C++) | **D+** | `3.6 / 10` | Red Orbs & Proud Souls counters, `Devil Trigger` gauge float, instant `SSS` Style Rank multiplier, and HP. |
| **064** | **Heroes of Might and Magic III (HD/HotA)** | New World Computing C++ (x86) | **D+** | `3.6 / 10` | Hero struct (`Movement Points` on the adventure map, `Mana`, primary stats), 7 kingdom resource array, and creature stack counts. |
| **065** | **Resident Evil 4 (2005 Classic / UHD)** | Capcom Custom C++ Engine (x86) | **D+** | `3.6 / 10` | Pesetas (`PTAS`), Leon & Ashley HP/MaxHP, Attaché Case 2D grid inventory items, and knife durability. |
| **066** | **Star Wars: Knights of the Old Republic (KOTOR)** | BioWare Odyssey Engine (x86 C++) | **D+** | `3.6 / 10` | Hooking the `d20` combat/persuasion RNG roll (always natural 20), Force Points, Light/Dark alignment, and Credits. |
| **067** | **Stronghold Crusader & Warcraft II** | Firefly 2D Isometric C++ (x86) | **D+** | `3.6 / 10` | Treasury Gold, Castle Popularity (`100`), stockpile goods (stone, iron, bread, weapons), and troop population cap. |
| **068** | **The Sims 2 / The Sims 3 (Offline)** | Maxis Custom C++ / Mono Sims3 | **D+** | `3.6 / 10` | Household Simoleons balance, the 6 Sim Motive floats (`Hunger`, `Energy`, `Bladder`, `Fun`, `Social`, `Hygiene`), and Lifetime Happiness. |
| **069** | **Shovel Knight & Katana ZERO** | Yacht Club C++ & GameMaker Studio | **C-** | `3.7 / 10` | Chronos slow-motion battery float in Katana ZERO (`data.win`), and relic Magic / Gold pouches in Shovel Knight. |
| **070** | **Bastion & Transistor** | Supergiant Custom C# / MonoGame | **C-** | `3.8 / 10` | Fragments currency, Spirit tonics, Function `MEM` slot capacity limit in Transistor, and Turn() planning energy. |
| **071** | **FTL: Faster Than Light** | Subset Custom C++ Engine | **C-** | `3.8 / 10` | Ship `Hull` integrity, `Scrap` currency, Fuel, Missiles, Drone Parts, and reactor power bar allocation across subsystems. |
| **072** | **Geometry Dash** | Cocos2d-x C++ (`libcocos2d.dll`) | **C-** | `3.8 / 10` | Patching `PlayLayer::destroyPlayer` (Noclip), `PlayerObject` gravity/speed floats, and traversing `CCNode` scene trees. |
| **073** | **Loop Hero & Inscryption** | GameMaker Studio & Unity Engine | **C-** | `3.8 / 10` | Camp resource structs and card deck arrays in Loop Hero (`data.win`), and card Attack/HP & scale teeth in Inscryption. |
| **074** | **The Binding of Isaac: Repentance** | Custom C++20 + Lua 5.3 (x86) | **C-** | `3.8 / 10` | `Entity_Player` struct, Red/Soul/Black heart bitmasks, `Tear Delay` fire-rate formula, active item charge, and pedestal item IDs. |
| **075** | **Barony** | Custom 3D Voxel C++ Engine | **C-** | `3.9 / 10` | `Stat` struct (`HP`, `MP`, `STR`, `DEX`), cursed/blessed item `beatitude` flags, hunger timer, and zero spell mana cost. |
| **076** | **Darkest Dungeon 1** | Red Hook Custom C++ Engine (x64) | **C-** | `3.9 / 10` | Locking hero Stress at `0` (preventing Afflictions/Heart Attacks), Torchlight at `100`, Gold, and Heirloom crests. |
| **077** | **Rogue Legacy 1 & 2** | C# MonoGame (RL1) & Unity Engine (RL2) | **C-** | `3.9 / 10` | Manor upgrade Gold, double-jump/dash runes, Mana pool, and armor `Resolve` weight capacity. |
| **078** | **Spelunky HD & Spelunky 2** | Custom C++ Engine (x86/x64) | **C-** | `3.9 / 10` | Rope & Bomb counters, Ghost spawn timer freeze (`0`), Jetpack/Kapala equipment bitflags, and teleport coordinates. |
| **079** | **Brotato & Halls of Torment** | Godot Engine 3/4 (GDScript / C++) | **C-** | `4.0 / 10` | Unpacking Godot `.pck` archives, Materials currency, primary stats (`Harvesting`, `Luck`, `Attack Speed`, `Armor`), and HP. |
| **080** | **Celeste** | C# XNA / FNA / Monocle Engine | **C-** | `4.0 / 10` | `Player.Dashes` field (infinite mid-air dashes), `Player.Stamina` (infinite wall-climb grip), and sub-pixel velocity vectors. |
| **081** | **Core Keeper & Forager** | Unity Engine & GameMaker Studio | **C-** | `4.0 / 10` | Pickaxe durability, food saturation, and skill points in Core Keeper; infinite energy and coins in Forager. |
| **082** | **Dead Cells** | Heaps.io Engine (Haxe -> HashLink VM) | **C-** | `4.0 / 10` | HashLink VM bytecode (`hlboot.dat`), Cells, Gold, `Brutality`/`Tactics`/`Survival` scroll counts, and skill cooldowns. |
| **083** | **Hotline Miami 1 & 2** | GameMaker / SilverWare C++ | **C-** | `4.0 / 10` | Equipped weapon magazine ammo, `Combo Window` expiration timer freeze, and patching bullet collision checks on the player. |
| **084** | **Undertale & Deltarune** | GameMaker Studio (`data.win` VM) | **C-** | `4.0 / 10` | GameMaker dynamic `double` hash-table variables (`global.hp`, `global.gold`, battle box Soul `(X,Y)` coords) and `data.win` bytecode. |
| **085** | **Blasphemous 1 & 2** | Unity Engine Mono (x64) | **C** | `4.1 / 10` | Tears of Atonement currency, `Fervour` prayer bar, Bile Flask charges, and Penitent One health. |
| **086** | **Ori and the Blind Forest & Will of the Wisps** | Unity Engine (Moon Studios x64) | **C** | `4.1 / 10` | Life & Energy cells, `Spirit Light` currency, Spirit Shard slots, and infinite mid-air jumps/dashes. |
| **087** | **Punch Club 1 & 2** | Unity Engine Mono (C#) | **C** | `4.1 / 10` | Decompiling `Assembly-CSharp.dll` in `dnSpyEx`, disabling daily `Stat Decay`, and locking Energy/Hunger/Mood bars. |
| **088** | **Streets of Rogue (v98)** | Unity Engine Mono (x64) | **C** | `4.1 / 10` | Cheat Engine Mono Dissector: `Agent`, `InvDatabase`, and `Stat` classes, infinite weapon durability, EXP hook, and trait points. |
| **089** | **Cult of the Lamb** | Unity Engine Mono (x64) | **C** | `4.2 / 10` | Follower `Faith`, Hunger, and Village Hygiene bars, Gold coins, and Crusade Fervour / Tarot card multipliers. |
| **090** | **Disco Elysium** | Unity Engine Mono (x64) | **C** | `4.2 / 10` | Skill Points, `Morale` & `Health` pips, Réal currency, and patching `2d6` skill check rolls to always succeed. |
| **091** | **Enter the Gungeon** | Unity Engine Mono (x64) | **C** | `4.2 / 10` | `PlayerController` & `HealthHaver` classes, infinite `Blanks`, Keys, Hegemony Credits, zero spread, and dodge-roll i-frames. |
| **092** | **Graveyard Keeper** | Unity Engine Mono (C#) | **C** | `4.2 / 10` | `WorldGameObject` & `PlayerComponent` classes, infinite Energy, Red/Green/Blue tech points, and corpse `White Skulls` quality. |
| **093** | **Slay the Spire** | Java / LibGDX Framework (JVM) | **C** | `4.2 / 10` | Decompiling `desktop-1.0.jar` (`Jadx`/`Recaf`) or scanning `AbstractPlayer.currentHealth`, combat `EnergyManager`, and Gold. |
| **094** | **Balatro** | LÖVE 2D Framework (LuaJIT) | **C** | `4.3 / 10` | Extracting the ZIP archive appended to `Balatro.exe`, inspecting Lua state tables (`G.GAME.dollars`, `hands_left`, `discards_left`), and Joker multipliers. |
| **095** | **Subnautica (Original)** | Unity Engine Mono (x64) | **C** | `4.3 / 10` | `Oxygen` manager, `LiveMixin` health component, battery/power-cell charge, Cyclops `CrushDamage` depth, and blueprint unlocks. |
| **096** | **The Forest** | Unity Engine Mono (x64) | **C** | `4.3 / 10` | `LocalPlayer -> Stats` class: Energy, Stamina, Fullness, Thirst, Creepy Armor, and instant blueprint construction. |
| **097** | **Cuphead** | Unity Engine Mono (x64) | **C** | `4.4 / 10` | `PlayerStatsManager` (HP & `SuperMeter` Ex-cards), `LevelPlayerWeaponManager` damage multipliers, and Gold coins. |
| **098** | **Hollow Knight** | Unity Engine Mono (x64) | **C** | `4.4 / 10` | `HeroController.instance` & `PlayerData`: infinite Soul (`MPCharge`), `Geo`, `charmSlots` notch capacity, and Shade Cloak cooldown. |
| **099** | **Kerbal Space Program** | Unity Engine Mono (x64) | **C** | `4.4 / 10` | Infinite LiquidFuel/Oxidizer/MonoPropellant in `PartResource`, ElectricCharge, R&D `Science` points, and career Funds. |
| **100** | **Raft & Green Hell** | Unity Engine Mono (x64) | **C** | `4.4 / 10` | Thirst/Hunger & Hook durability in Raft; Macronutrients (Proteins/Fats/Carbs), `Sanity`, and Stamina in Green Hell. |
| **101** | **Cities: Skylines** | Unity Engine Mono (x64) | **C** | `4.5 / 10` | `EconomyManager` treasury balance, eliminating ground/water pollution, and unlocking all 25/81 map tiles. |
| **102** | **Pillars of Eternity & Pathfinder: Wrath of the Righteous** | Unity Engine Mono (x64) | **C** | `4.5 / 10` | Party attribute blocks, per-rest spell casts, Gold, Crusade army morale, and `d20` attack/saving-throw roll hooks. |
| **103** | **Stardew Valley** | .NET / MonoGame (x64 C#) | **C** | `4.5 / 10` | `StardewValley.Game1.player` singleton: infinite `stamina`, Gold, `DailyLuck` max roll, watering can water, and clock freeze. |
| **104** | **Terraria** | C# XNA / FNA (.NET JIT) | **C** | `4.5 / 10` | JIT signature scanning `Terraria.Player::Update`: infinite wing flight (`wingTime`), mana, pickaxe `blockRange`, and item IDs. |
| **105** | **Lethal Company (Offline Solo)** | Unity Mono + Netcode (x64) | **C+** | `4.6 / 10` | Authoring a `BepInEx + Harmony` C# plugin for `PlayerControllerB`: infinite `sprintMeter`, battery charge, zero carry weight, and Quota. |
| **106** | **Unturned (Offline Sandbox)** | Unity Engine Mono (x64) | **C+** | `4.6 / 10` | `SDG.Unturned` namespace: `PlayerLife` (HP/Food/Water/Virus), `UseableGun` (zero recoil/spread), and vehicle fuel/health. |
| **107** | **Valheim (Offline Solo World)** | Unity Engine Mono (x64) | **C+** | `4.6 / 10` | BepInEx/Harmony hooks on `Player`: infinite `m_stamina` & `m_eitr`, `m_maxCarryWeight`, and unrestricted metal portal teleportation. |
| **108** | **7 Days to Die (Offline Singleplayer)** | Unity Engine Mono (x64) | **C+** | `4.7 / 10` | Skill Points, Stamina, core temperature, stealth meter, and `BlockDamage` multiplier for instant mining. |
| **109** | **Project Zomboid (Solo Sandbox)** | Java + LWJGL + Lua Scripting | **C+** | `4.7 / 10` | Hooking the Java/Lua VM (`IsoGameCharacter`), clearing zombie infection (`isInfected = false`), endurance, panic, and carry weight. |
| **110** | **Subnautica: Below Zero** | Unity Engine (x64) | **C+** | `4.7 / 10` | `OxygenManager`, `LiveMixin` health component, body temperature float, Seatruck crush depth, and Ion Cube energy. |
| **111** | **RimWorld** | Unity Engine Mono (x64) | **C+** | `4.8 / 10` | Harmony hooks on `Pawn_NeedsTracker` (colonist mood/hunger), `SkillRecord` (level 20 without XP decay), and instant construction. |
| **112** | **Satisfactory** | Unreal Engine 4 / 5 (x64 C++) | **C+** | `4.8 / 10` | Jetpack fuel, FICSIT `AWESOME Sink` coupons, inventory slots, radiation immunity, and power grid capacity. |
| **113** | **Kenshi** | Ogre3D C++ Engine (`kenshi_x64.exe`) | **C+** | `4.9 / 10` | Cats currency, character limb health struct (Head, Chest, Stomach, Left/Right Arms & Legs -> `100.0f`), hunger, and stat XP multiplier. |
| **114** | **Vampire Survivors & ULTRAKILL** | Unity Engine Mono (x64) | **C+** | `4.9 / 10` | Magnet pickup radius & wave timers in Vampire Survivors; `NewMovement` stamina dashes, `StyleHUD`, and weapon cooldowns in ULTRAKILL. |
| **115** | **Fallout: New Vegas & Fallout 4** | Gamebryo (x86) & Creation Engine (x64) | **B-** | `5.0 / 10` | `Actor` struct, S.P.E.C.I.A.L. stats, `95%` hit chance & Action Points in `V.A.T.S.`, Bottle Caps (`0xF`), and Power Armor Fusion Core charge. |
| **116** | **Mount & Blade: Warband** | TaleWorlds Custom C++ Engine | **B-** | `5.0 / 10` | Party size limit, `Morale`, `Renown`, Denars, troop XP upgrade tables, and world-map party movement speed. |
| **117** | **The Elder Scrolls IV: Oblivion** | Gamebryo Engine (x86 C++) | **B-** | `5.0 / 10` | Health, Magicka, Fatigue, unbreakable Lockpicks during tumbler minigame, enchanted weapon Soul Gem charges, and Gold. |
| **118** | **The Elder Scrolls V: Skyrim SE** | Creation Engine (x64 C++) | **B-** | `5.0 / 10` | `PlayerCharacter` singleton, `ActorValueOwner` VMT (HP/Magicka/Stamina/CarryWeight), Dragon Shout cooldown, and Papyrus VM hooks. |
| **119** | **BioShock 1 & BioShock 2 Remastered** | Modified Unreal Engine 2.5 (x64) | **B-** | `5.1 / 10` | `ADAM` for Plasmid slots, `EVE` hypo mana, vending machine Dollars, and auto-completing pipe/needle hacking minigames. |
| **120** | **Dragon Age: Origins & II** | BioWare Eclipse / Lycium Engine | **B-** | `5.1 / 10` | Party attribute arrays (`Strength`, `Willpower`, `Magic`, `Cunning`), spell cooldown timers, companion approval, and Gold Sovereigns. |
| **121** | **Mass Effect 1 / 2 / 3 (Legendary Edition)** | Unreal Engine 3 (x64 C++) | **B-** | `5.1 / 10` | `Paragon`/`Renegade` morality points, Credits, Element Zero / Platinum / Iridium / Palladium probes, and weapon heat sink cooldowns. |
| **122** | **Crysis 1 / Warhead / Crysis 2 & 3** | CryEngine 2 & CryEngine 3 (x86/x64) | **B-** | `5.2 / 10` | Nanosuit energy float (`Suit Energy` for infinite Cloak & Armor modes), Nano-Catalysts, and zero weapon recoil/spread. |
| **123** | **Dead Space (2008) & Dead Space 2** | Visceral Engine (x86 C++) | **B-** | `5.2 / 10` | Bench `Power Nodes`, `Stasis` module energy float, vacuum Oxygen timer, Credits, and Plasma Cutter ammo. |
| **124** | **Far Cry 3 & Far Cry 4** | Ubisoft Dunia Engine 2 (x86/x64) | **B-** | `5.2 / 10` | Skill Points, wallet/rucksack capacity without hunting pelts, Syringe buff timers, sniper breath, and zero recoil. |
| **125** | **S.T.A.L.K.E.R.: Call of Pripyat (OpenXRay)** | X-Ray Engine 1.6 (C++ & Lua) | **B-** | `5.3 / 10` | `CActor` class in `xrGame.dll`: radiation, bleeding, psy-health, carry weight (`MaxWalkWeight`), rubles, and weapon condition. |
| **126** | **S.T.A.L.K.E.R.: Shadow of Chernobyl & Clear Sky** | X-Ray Engine 1.0 / 1.5 (`xrGame.dll`) | **B-** | `5.3 / 10` | `CActor` stamina, radiation, bleeding, `max_walk_weight`, artifact belt slots, and weapon jam probability. |
| **127** | **Sleeping Dogs & Saints Row: The Third / IV** | United Front Engine & Volition CTG | **B-** | `5.3 / 10` | Triad/Cop/Face XP meters, `Respect` level, superpower Data Clusters in Saints Row IV, and infinite ammo. |
| **128** | **Call of Duty 4: Modern Warfare & World at War (Solo/Zombies)** | IW 3.0 Engine (x86 C++) | **B** | `5.4 / 10` | Solo Zombies `Points`, `Ray Gun` ammo, Juggernog perk flags, and `cg_t` / `centity_t` structs for bot/zombie ESP. |
| **129** | **Counter-Strike: Source & Garry's Mod** | Source Engine (x86/x64) | **B** | `5.4 / 10` | Calling `CreateInterface("VClientEntityList003")`, entity iteration, `[3][4]` bone matrix extraction, DX9 `EndScene` ImGui ESP, and GMod Lua. |
| **130** | **Half-Life 2 & Portal 2** | Source Engine (`client.dll` & `engine.dll`) | **B** | `5.4 / 10` | Walking `ClientClass` linked list to dump **Netvars** (`DT_BasePlayer`), `CreateMove` VMT hook, AUX suit power, and portal surface placement. |
| **131** | **Portal 1 & Team Fortress 2 (Offline Bots)** | Source Engine (x86/x64 C++) | **B** | `5.4 / 10` | Velocity vectors for Accelerated Back Hopping (`ABH`), Portal Gun fire angles, and offline bot Netvars/crit bucket. |
| **132** | **Call of Duty: Black Ops I & II (Campaign & Solo Zombies)** | Treyarch IW Engine (x86 C++) | **B** | `5.5 / 10` | Solo Zombies points, `Pack-a-Punch` upgraded weapon ammo, player health, and camera FOV float. |
| **133** | **Left 4 Dead 2 (Offline Singleplayer)** | Source Engine (x86) | **B** | `5.5 / 10` | Special Infected & `Tank`/`Witch` Netvars, removing melee `Shove Cooldown` fatigue, shotgun spread, and Survivor health/temp-HP. |
| **134** | **Mirror's Edge (2008)** | Unreal Engine 3 (x86 C++) | **B** | `5.5 / 10` | Faith's horizontal `Velocity` vector, `Reaction Time` slow-motion gauge, gravity modifier for super-jumps, and speedrun timers. |
| **135** | **Borderlands 2 & The Pre-Sequel** | Unreal Engine 3 (x86 C++) | **B** | `5.6 / 10` | Scanning UE3 `GObjects` & `GNames` tables, modular weapon generator (swapping barrel/grip parts & rarity in RAM), Golden Keys, and `Badass Tokens`. |
| **136** | **Dishonored 1 & BioShock Infinite** | Unreal Engine 3 (Modified x86) | **B** | `5.6 / 10` | Piero's Spiritual Remedy mana auto-regen, `Blink` teleport range limit bypass, Corvo's Runes, Bone Charms, and `Salts`/Silver Eagles. |
| **137** | **Dishonored 2 & Prey (2017)** | Void Engine (id Tech 5) & CryEngine 4 (x64) | **B** | `5.6 / 10` | `Neuromods` & Psi Pool in Prey, Recycler Charge material yield, and Void mana / runes in Dishonored 2. |
| **138** | **Outlast 1 & Outlast 2** | Unreal Engine 3.5 (x64 C++) | **B** | `5.6 / 10` | Camcorder night-vision battery charge float (`1.0f`), spare battery count, bandages, and infinite sprint stamina. |
| **139** | **Batman: Arkham Asylum & Arkham City** | Unreal Engine 3 (Rocksteady x86) | **B** | `5.7 / 10` | Freeflow `Combo Counter` (triggering Critical Strikes / Special Takedowns after 1 hit), Glide speed vectors, and WayneTech upgrade points. |
| **140** | **Deus Ex: Human Revolution & Mankind Divided** | Crystal Engine & Dawn Engine (x64) | **B** | `5.7 / 10` | `Praxis Kits`, biocell energy bars, credits, hacking terminal countdown timer freeze, and infinite `Glass-Shield` cloak. |
| **141** | **XCOM: Enemy Unknown & XCOM 2: War of the Chosen** | Unreal Engine 3.5 (x64 C++ & Kismet) | **B** | `5.7 / 10` | Soldier `Action Points` (infinite moves per turn), `100% Aim` hit chance, `Supplies`, `Intel`, Alien Alloys, and Elerium. |
| **142** | **Assetto Corsa** | Kunos Custom C++ Physics Engine | **B+** | `5.8 / 10` | Tire `Grip` multiplier, tire temperature/wear floats, hybrid `KERS`/`ERS` battery charge, and reading `acpmf_physics` Shared Memory. |
| **143** | **Euro Truck Simulator 2** | SCS Prism3D Engine (x64 C++) | **B+** | `5.8 / 10` | Economy (`Money`, `XP`), zero truck/trailer/cargo damage (`0.0f`), speed limiter removal, and `scs-telemetry.dll` shared memory. |
| **144** | **Grand Theft Auto IV: The Complete Edition** | RAGE Engine (x86/x64 C++) | **B+** | `5.8 / 10` | Niko's Health, Armor, Cash, Wanted Level stars, vehicle deformation immunity, and Euphoria ragdoll/gravity physics. |
| **145** | **Max Payne 3 & L.A. Noire** | RAGE Engine & Team Bondi Engine | **B+** | `5.8 / 10` | `Bullet Time` gauge, `Painkillers`, Intuition Points during interrogations in L.A. Noire, and infinite ammo. |
| **146** | **Alien: Isolation & SOMA** | Cathode Engine & Frictional HPL3 Engine | **B+** | `5.9 / 10` | Flamethrower fuel, flashlight & motion tracker battery, crafting `Scrap`, and disabling Xenomorph AI sensory detection in `Cathode`. |
| **147** | **Grand Theft Auto V Legacy (Story Mode)** | RAGE Engine (x64 C++) | **B+** | `5.9 / 10` | `CPedFactory` (`WorldPtr`), `CReplayInterface` entity list, `Native Invoker` script table, and `CHandlingData` vehicle physics. |
| **148** | **Metal Gear Solid V: The Phantom Pain** | Konami Fox Engine (x64 C++ & Lua) | **B+** | `5.9 / 10` | Mother Base `GMP` funds, processed resources, infinite weapon suppressor durability, NVG battery, and Fulton recovery balloons. |
| **149** | **Assassin's Creed II / IV Black Flag / Odyssey** | Ubisoft Anvil / AnvilNext 2.0 (x64) | **B+** | `6.0 / 10` | Florins/Drachmae, `Jackdaw` ship hull upgrade metal/wood, naval mortar ammo, ability Adrenaline segments, and stealth bush flags. |
| **150** | **Batman: Arkham Origins & Arkham Knight** | Unreal Engine 3 (Modified x64) | **B+** | `6.0 / 10` | Batmobile Afterburner & 60mm cannon energy, `WayneTech` points, Combo multiplier lock, and Riddler trial timer freeze. |
| **151** | **Dying Light 1 & 2** | Techland Chrome Engine 6 / C-Engine | **B+** | `6.0 / 10` | Parkour & combat Stamina floats, unbreakable melee weapon durability, UV Flashlight battery, zero `Grappling Hook` cooldown, and night timer. |
| **152** | **Kingdom Come: Deliverance** | CryEngine 3.8.6 (x64 C++ & XML/Lua) | **B+** | `6.0 / 10` | Henry's Health, Stamina, Nourishment, Energy, Groschen, `Saviour Schnapps` (saving without consuming), and armor durability. |
| **153** | **Metro 2033 Redux & Metro Exodus** | 4A Engine (x64 C++) | **B+** | `6.0 / 10` | Gas mask filter countdown timer, Tikhar pneumatic air pressure float, Military-Grade Rounds currency, NVG battery, and weapon dirtiness. |
| **154** | **Middle-earth: Shadow of Mordor & Shadow of War** | LithTech Firebird Engine (x64 C++) | **B+** | `6.0 / 10` | Elven `Focus` (bow slow-mo), `Wrath` bar, Mirian currency, Skill Points, and editing Orc Captain traits/levels in the **Nemesis System**. |
| **155** | **Control & Alan Wake Remastered** | Remedy Northlight Engine (x64 DX12) | **B+** | `6.1 / 10` | Telekinetic `Launch` energy float, Ability Points, `Source` currency, Service Weapon ammo regen, and Alan Wake's flashlight batteries. |
| **156** | **Cyberpunk 2077** | REDengine 4 (x64 DirectX 12 & redscript) | **B+** | `6.1 / 10` | `StatPoolsSystem` (Health, Cyberdeck `RAM`, Stamina), Eurodollars, `Sandevistan` cooldown timer, Street Cred, and Perk/Attribute points. |
| **157** | **DOOM (2016) & DOOM Eternal** | id Tech 6 & id Tech 7 (x64 Vulkan) | **B+** | `6.1 / 10` | Chainsaw fuel pips, `Crucible` charges, `Blood Punch` gauge, unlocking restricted console variables (`CVARs`), and `vkQueuePresentKHR` hook. |
| **158** | **Forza Horizon 4 & 5 (Offline Solo Mode) & BeamNG.drive** | ForzaTech & Torque3D Soft-Body Physics | **B+** | `6.1 / 10` | Credits (`CR`), Skill Chain drift score multiplier, gravity & engine torque curves in BeamNG.drive (`Lua` + C++ node/beam physics). |
| **159** | **HITMAN 2 & HITMAN World of Assassination** | IO Interactive Glacier 2 Engine (x64) | **B+** | `6.1 / 10` | RTTI classes `ZHitman5` & `ZActor`, NPC `Enforcer` suspicion gauge timers, locking the `Silent Assassin` rating flag, and infinite Instinct. |
| **160** | **The Witcher 3: Wild Hunt (Next-Gen)** | REDengine 3 (x64 C++ & WitcherScript) | **B+** | `6.1 / 10` | RTTI class `CR4Player`, potion `Toxicity` float, Sign `Stamina`, sword/armor durability, inventory weight, and enabling the debug script console. |
| **161** | **Watch Dogs 1 & Watch Dogs 2** | Ubisoft Disrupt Engine (x64 C++) | **B+** | `6.1 / 10` | Profiler smartphone/Botnet battery charge for hacks, Cash, `Research Points`, and Felony/Police heat level suppression. |
| **162** | **Escape the Backrooms & Phasmophobia** | Unreal Engine 4 & Unity IL2CPP | **A-** | `6.2 / 10` | Locking `Sanity` drain, infinite sprint stamina, and building an `FNamePool` / Entity ESP to visualize AI monster patrol routes. |
| **163** | **Ghostrunner 1 & 2** | Unreal Engine 4 (x64 C++) | **A-** | `6.2 / 10` | Dumping UE4 SDK (`Dumper-7`), infinite mid-air slow-mo dash (`Sensory Boost`), zero ability cooldowns, and locking death counter at `0`. |
| **164** | **KovaaK's (Aim Trainer)** | Unreal Engine 4 (x64 C++) | **A-** | `6.2 / 10` | Ideal **Dumper-7** training ground: UE4 SDK dump, `UWorld -> PersistentLevel -> Actors` traversal, 3D target capsules, and `ProcessEvent` hook. |
| **165** | **Palworld (Offline Singleplayer)** | Unreal Engine 5 (x64 C++) | **A-** | `6.3 / 10` | Traversing `GWorld` actor array, Pal Sphere `100% Capture Rate` formula, base work speed, Ancient Technology Points, and carry weight. |
| **166** | **The Outer Worlds & Star Wars Jedi: Fallen Order / Survivor** | Unreal Engine 4 (x64 C++) | **A-** | `6.3 / 10` | Tactical Time Dilation (`TTD`) meter, Jedi `Force Meter`, BD-1 healing stim canisters, Skill Points, and Bits. |
| **167** | **Atomic Heart & S.T.A.L.K.E.R. 2: Heart of Chornobyl** | Unreal Engine 4 & Unreal Engine 5 (x64) | **A-** | `6.4 / 10` | Neuropolymer & glove energy in Atomic Heart; Coupons, stamina, radiation, and carry weight inside `GWorld` in S.T.A.L.K.E.R. 2. |
| **168** | **Dead Space Remake (2023) & Dragon Age: The Veilguard** | EA Frostbite Engine (x64 DX12) | **A-** | `6.4 / 10` | Navigating Frostbite's `TypeInfo` reflection & `ClientGameContext`: upgrade `Nodes`, Credits, Stasis energy, and Isaac Clarke's RIG HP. |
| **169** | **Deep Rock Galactic (Offline Solo Mode)** | Unreal Engine 4 (x64 C++) | **A-** | `6.4 / 10` | Rechargeable `Flares` count, Minigun/Drills overheat gauge, Engineer turret ammo, mined mineral multiplier (`Morkite`/`Gold`), and gravity. |
| **170** | **Lies of P & Black Myth: Wukong** | Unreal Engine 4 & Unreal Engine 5 (x64) | **A-** | `6.5 / 10` | Widening `Perfect Guard` parry window frames, Legion Arm / weapon blade `Durability`, `Fable Arts` / Mana bars, and Ergo / Will. |
| **171** | **Warhammer 40,000: Space Marine 2 (Offline Campaign)** | Saber Swarm Engine (x64 C++) | **A-** | `6.5 / 10` | Astartes Armor segments, Health, Titus's `Righteous Fury` ability meter, plasma weapon overheat float, and Bolter ammo. |
| **172** | **Aimlabs & Slime Rancher 2** | Unity IL2CPP (x64 Native Assembly) | **A** | `6.6 / 10` | Recovering metadata via **Il2CppDumper** (`GameAssembly.dll` + `global-metadata.dat`), importing symbols into Ghidra, and hooking via **MinHook**. |
| **173** | **Hades I & Hades II** | Supergiant Custom C++ & Lua 5.2 Engine (x64) | **A** | `6.6 / 10` | Zagreus/Melinoë HP, `Darkness`, Chthonic Keys, Nectar, Titan Blood, `Death Defiance` charges, and live-editing Olympian Boon Lua scripts. |
| **174** | **Subnautica: Below Zero & Sons of the Forest** | Unity Engine Mono / IL2CPP (x64) | **A** | `6.7 / 10` | Symbol recovery with `Il2CppDumper`, body temperature, oxygen, infinite logs in hand (`LogHack`) for instant building, and 3D printer resin. |
| **175** | **Risk of Rain 2** | Unity Engine Mono / IL2CPP (x64) | **A** | `6.8 / 10` | Hooking `CharacterBody::RecalculateStats`, `Lunar Coins` counter, item stack count arrays, Gold, and teleporter charge speed. |
| **176** | **Genshin Impact / Star Rail (Local Private Sandbox Study)** | Modified Unity IL2CPP (Custom Metadata) | **A** | `6.9 / 10` | Studying `global-metadata.dat` header obfuscation & string literal encryption on local offline private sandboxes. |
| **177** | **Zenless / Honkai (Offline Local Server Architecture Lab)** | Unity IL2CPP + Custom Metadata Encryption | **A** | `6.9 / 10` | Locating `Il2CppCodeRegistration` & `Il2CppMetadataRegistration` dispatch tables in stripped binaries and dumping protobuf schemas. |
| **178** | **Don't Starve Together & Starbound** | Klei C++/Lua & Chucklefish C++/Lua 5.3 | **A+** | `7.0 / 10` | Hooking native `lua_State*` to inspect `ThePlayer.components.health`/`sanity`/`hunger`, and reversing Matter Manipulator structs in Starbound. |
| **179** | **God of War (2018) & God of War Ragnarök** | Santa Monica Proprietary Engine (x64 DX12) | **A+** | `7.0 / 10` | `Spartan Rage` meter, `Hacksilver`, Kratos & Atreus XP, Runic Attack cooldown timers, and enemy Stun bar multipliers. |
| **180** | **PAYDAY 2 (Offline Crime.Net Solo)** | Diesel Engine 2.0 (C++ & LuaJIT) | **A+** | `7.0 / 10` | Intercepting `lua_call` / `luaL_loadbuffer` (**SuperBLT** architecture), modifying `tweak_data`, bypassing the 4-pager stealth alarm limit, and Skill Points. |
| **181** | **Ghost of Tsushima Director's Cut & Death Stranding** | Sucker Punch Engine & Decima Engine (x64) | **A+** | `7.1 / 10` | Jin Sakai's `Resolve` orbs, `Supplies`, Technique Points; and Sam's cargo balance stability & exoskeleton battery in Death Stranding. |
| **182** | **Horizon Zero Dawn & Marvel's Spider-Man Remastered** | Decima Engine & Insomniac Engine (x64 DX12) | **A+** | `7.1 / 10` | Metal `Shards` & bow Concentration slow-mo in Decima; infinite web-shooters, Focus bar, and Tech Parts in Insomniac's engine. |
| **183** | **Sid Meier's Civilization VI & Hearts of Iron IV** | Firaxis LORE Engine & Clausewitz Engine | **A+** | `7.1 / 10` | Treasury Gold, Faith/Science/Culture per turn, Fog of War (`MapVisibility`) bitmasks, unit movement points, and Political Power in HoI4. |
| **184** | **NieR: Automata & Bayonetta** | PlatinumGames Engine (x64/x86 C++) | **A+** | `7.2 / 10` | `G` currency, `Plug-in Chips` memory capacity (128 limit bypass), Pod program cooldowns, and `Witch Time` duration. |
| **185** | **Resident Evil 7 Biohazard & Resident Evil Village** | Capcom RE Engine (x64 Native + Managed VM) | **A+** | `7.2 / 10` | `REFramework` reflection (`via.ManagedObject`), `Lei` currency, Duke's treasures, infinite Magnum ammo, and disabling Lady Dimitrescu's AI. |
| **186** | **Baldur's Gate 3 & Divinity: Original Sin 2** | Larian Divinity Engine 4.0 (x64 ECS) | **A+** | `7.3 / 10` | Pure **Entity-Component-System (ECS)** architecture: component pools, `Spell Slots`, Action Points, `d20` roll hooks, and the Osiris story VM. |
| **187** | **Monster Hunter: World & Monster Hunter: Rise** | MT Framework & Capcom RE Engine (x64) | **A+** | `7.3 / 10` | Purple weapon `Sharpness` lock, hunter stamina, `Wirebug` cooldown gauges, `Zenny`, Guild Points, and monster part-break thresholds. |
| **188** | **Resident Evil 2 / 3 / 4 Remake & Devil May Cry 5** | Capcom RE Engine (x64 Native + Managed VM) | **A+** | `7.3 / 10` | Internal RE Engine reflection (`via.ManagedObject`), enemy HP display, unbreakable Combat Knives, Dynamic Difficulty (`GameRankSystem`), and `Devil Trigger`. |
| **189** | **Crusader Kings III, Europa Universalis IV & Stellaris** | Paradox Clausewitz + Jomini Engine (x64) | **S-** | `7.4 / 10` | Gold, Prestige, Piety, Dynasty Renown, patching the `Ironman` memory flag to enable the developer console, and empire alloys/energy in Stellaris. |
| **190** | **Dark Souls III & Sekiro: Shadows Die Twice** | FromSoftware Dantelion Engine (x64) | **S-** | `7.5 / 10` | `WorldChrMan` singleton, dodge-roll invulnerability frame (`i-frame`) animation flags, `Posture` bar in Sekiro, and live `Param` table patching. |
| **191** | **Total War: Warhammer III & Rome II** | Creative Assembly Warscape Engine (x64) | **S-** | `7.5 / 10` | Faction treasury Gold, `Winds of Magic` battle reserve float, campaign army movement range, and unit entity health pools. |
| **192** | **Armored Core VI: Fires of Rubicon & Nioh 2** | FromSoftware Dantelion 2 & Koei Tecmo Engine | **S-** | `7.6 / 10` | AC generator energy (`EN`), `ACS Strain` stagger threshold, `COAM` credits, Repair Kits; and Amrita / `Ki` pulse recovery in Nioh 2. |
| **193** | **Elden Ring + Shadow of the Erdtree (Offline Mode)** | FromSoftware Dantelion 2 (x64 DX12) | **S-** | `7.6 / 10` | `CSChrIns` hierarchy, applying buffs via `SpEffect` IDs, `Poise`, Scadutree Blessing multipliers, and rendering 3D hitboxes over DX12. |
| **194** | **Persona 5 Royal & Yakuza 0 / Like a Dragon** | P-Studio Engine & RGG Dragon Engine (x64) | **S** | `7.7 / 10` | Yen, Persona `SP` mana, Joker's Social Stats, Persona Compendium stat/skill overrides, and Yen/Style points in Yakuza 0. |
| **195** | **Factorio & Noita** | Custom C++20 DOD & FallingEverything Engine | **S** | `7.8 / 10` | `Structure of Arrays (SoA)` slab allocators in Factorio; cellular automata pixel grid, Wand `Cast Delay`/`Recharge` structs, and PRNG seed in Noita. |
| **196** | **Zelda: Breath of the Wild & Tears of the Kingdom** | Cemu (PowerPC Big-Endian) & Ryujinx (ARM64) | **S+** | `8.1 / 10` | Cross-ISA RE: scanning `Big-Endian Float` stamina & `4 Byte Big Endian` weapon durability in Cemu, and patching `ARM64` (`AArch64`) instructions in Switch NSO. |
| **197** | **Minecraft: Java Edition (Offline Singleplayer)** | JVM Bytecode + LWJGL OpenGL (JNI/JVMTI) | **SS-** | `8.4 / 10` | Injecting a native C++ DLL, attaching to the JVM via `JNI_GetCreatedJavaVMs` & `JVMTI`, resolving obfuscated mappings, and runtime class transformation. |
| **198** | **No Man's Sky (Offline Mode)** | Hello Games Procedural Engine (x64 Vulkan) | **SS** | `8.6 / 10` | Mathematical procedural generation: galaxy seed hashes, voxel terrain noise functions, Hyperdrive fuel, and packed binary save structures. |
| **199** | **Red Dead Redemption 2 (Offline Story Mode)** | RAGE Engine (x64 Vulkan/DX12 + Arxan) | **SS+** | `8.9 / 10` | Analyzing **Arxan** background integrity verification threads (hashing `.text` for `0xE9` hooks) and implementing stealth VMT / Hardware Breakpoint (`DR0`–`DR3`) hooks. |
| **200** | **Star Citizen (Offline Arena Commander) & Diablo 1 (DevilutionX)** | StarEngine (64-bit Double Coords) & Matching Decomp | **SSS+** | `9.8 / 10` | 64-bit `double`-precision planetary coordinates, nested ship Local Physics Grids, and `100% byte-accurate` matching C++ decompilation. |

</details>
<!-- TOP100_GAMES_END -->

---

## Reference Arsenals & Skill Tree

<details>
<summary><strong>Personal Steam Target Arsenal (48 curated offline games)</strong></summary>

| Game Title | Genre | Engine & Architecture | Tier | Difficulty | Reverse Engineering Focus |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Aim Hero** | 3D Aim Trainer | Unity (x86/x64) | **E** | `1.8 / 10` | Target sphere 3D coords `(X,Y,Z)`, ViewMatrix 4x4, camera Pitch/Yaw angles. |
| **Plants vs. Zombies GOTY** | Tower Defense | PopCap Framework (x86) | **E+** | `2.1 / 10` | [`PvZ.CT`](./Game_Hacking/PvZ.CT). Multi-level pointers, projectile ID swap, instant recharge. |
| **Castle Crashers** | 2D Hack-and-Slash | Custom 2D C++ (x86) | **E+** | `2.2 / 10` | Character XP/stat blocks, gold counter, juggle physics, potions. |
| **Deponia: Complete Journey** | Point-and-Click | Visionaire 2D (x86) | **E+** | `2.2 / 10` | Inventory combination arrays, dialogue bitmasks, puzzle flags. |
| **DOOM + DOOM II** | Retro 2.5D FPS | id Tech 1 / KEX | **D-** | `2.5 / 10` | Fixed-point (16.16) physics, `mobj_t` actor structs, sector lighting. |
| **POSTAL (Classic / Redux)** | Isometric Shooter | Custom C++ / UE4 | **D-** | `2.6 / 10` | Isometric coordinate vectors, ammo arrays, execute state flags. |
| **Unreal Tournament 99** | 3D Arena Shooter | Unreal Engine 1 (x86) | **D** | `2.9 / 10` | [`UnrealTournament_UT99.CT`](./Game_Hacking/UnrealTournament_UT99.CT). `UObject`/`APawn` hierarchy, shared AOB filter. |
| **Half-Life 1 / CS 1.6 / CZ** | Tactical FPS (Bots) | GoldSrc (x86 C++) | **D** | `3.0 / 10` | `cl_entity_s` array, `cl_enginefunc_t`, recoil vectors, bunnyhop flags. |
| **POSTAL 2** | Open-World FPS | Unreal Engine 2 (x86) | **D** | `3.1 / 10` | `UPawn` inventory linked list, cat-silencer counters, NPC AI states. |
| **Splinter Cell: Chaos Theory** | Tactical Stealth | Lead Engine (UE2.5 x86) | **D+** | `3.3 / 10` | Acoustic noise float, light-visibility float, night-vision battery. |
| **Far Cry 1** | Open-World FPS | CryEngine 1 (C++ & Lua) | **D+** | `3.3 / 10` | Binocular tag ranges, stamina floats, CryEngine entity tables. |
| **SimCity 4 / Evil Genius** | Strategy Sim | Custom 32-bit C++ | **D+** | `3.4 / 10` | Treasury gold, minion bars, power grid capacity, instant build hooks. |
| **SPORE** | Evolution Sandbox | Maxis Custom C++ (x86) | **D+** | `3.5 / 10` | Creature Editor complexity bypass, DNA pools, spaceship energy. |
| **LEGO Star Wars / Batman / LOTR** | Action Adventure | TT Games Nu2x | **D+** | `3.5 / 10` | True Jedi thresholds, 64-bit stud counters, Red Brick bitflags. |
| **UBERMOSH series** | Arcade Slicer | GameMaker Studio | **C-** | `3.7 / 10` | Bullet-cutting reflection frames, Brain-Power lock, timer freeze. |
| **The Binding of Isaac: Repentance** | 2D Roguelike | Custom C++20 + Lua 5.3 | **C-** | `3.8 / 10` | [`isaac-ng.CT`](./Game_Hacking/isaac-ng.CT). `Entity_Player` struct, heart bitmasks, stat lock. |
| **Geometry Dash** | Rhythm Platformer | Cocos2d-x C++ | **C-** | `3.8 / 10` | `PlayLayer::destroyPlayer` (noclip), `PlayerObject` gravity/speed floats. |
| **Chasm & Secrets of Grindea** | Action RPG | Custom C# / XNA (.NET) | **C-** | `3.8 / 10` | Procedural map reveal bitmasks, parry windows, drop tables. |
| **Barony** | 3D Roguelike | Custom C++ Voxel | **C-** | `3.9 / 10` | Character stat blocks, cursed item flags, hunger timers. |
| **Streets of Rogue (v98)** | Roguelike Stealth | Unity Mono (x64) | **C** | `4.1 / 10` | [`StreetsOfRogue_v98.CT`](./Game_Hacking/StreetsOfRogue_v98.CT). Mono Dissector, `Agent`/`Stat` classes, EXP hooks. |
| **Punch Club 1 & 2** | Management RPG | Unity Mono | **C** | `4.1 / 10` | dnSpyEx decompilation, daily stat decay bypass, Energy/Hunger locks. |
| **Graveyard Keeper** | Cemetery RPG | Unity Mono | **C** | `4.2 / 10` | `WorldGameObject` / `PlayerComponent`, tech points, corpse quality. |
| **Enter the Gungeon & Broforce** | Bullet-Hell / Action | Unity Mono | **C** | `4.2 / 10` | `PlayerController` & `HealthHaver`, Blanks, dodge-roll i-frames. |
| **Kingdom: Two Crowns & Moonlighter** | Strategy / RPG | Unity Mono | **C** | `4.3 / 10` | Coin pouch (`Wallet`), steed stamina, customer price thresholds. |
| **Slime Rancher 1 & Poly Bridge** | Sandbox / Physics | Unity Mono (x64) | **C** | `4.3 / 10` | Vacpack capacity, jetpack energy, hydraulic joint stress tensors. |
| **Stardew Valley & Terraria** | Survival Sandbox | .NET MonoGame / XNA | **C** | `4.5 / 10` | JIT signature scanning for `Terraria.Player::Update`, wing flight time. |
| **Lethal Company & Unturned** | Horror / Sandbox | Unity Mono (x64) | **C+** | `4.6 / 10` | BepInEx + Harmony C# plugin (`PlayerControllerB`), `SDG.Unturned`. |
| **Subnautica: Below Zero** | Survival | Unity (x64) | **C+** | `4.7 / 10` | `OxygenManager`, `LiveMixin`, body temperature, Seatruck depth limits. |
| **Skyrim Special Edition** | Open-World RPG | Creation Engine (x64) | **B-** | `5.0 / 10` | `PlayerCharacter` singleton, `ActorValueOwner` VMT, Papyrus hooks. |
| **Mount & Blade: Warband** | Medieval Sandbox | TaleWorlds C++ (x86) | **B-** | `5.0 / 10` | Party limits, renown/morale pointers, troop XP tables, combat speed. |
| **Dragon Age: Origins & II** | Party Tactical RPG | BioWare Eclipse / Lycium | **B-** | `5.1 / 10` | Party stat arrays, spell cooldown timers, companion approval offsets. |
| **Far Cry 2 & Xenus 2** | Open-World FPS | Dunia / Vital Engine ZL | **B-** | `5.1 / 10` | Weapon degradation, malaria timers, perk bitflags, reputation. |
| **Half-Life 2 / CS: Source / GMod** | Physics FPS | Source (`client.dll`) | **B** | `5.4 / 10` | Netvars dumping (`ClientClass`), `CreateMove` VMT, `[3][4]` bones. |
| **Spec Ops: The Line / A Story About My Uncle** | TPS / Platformer | Unreal Engine 3 (x86) | **B** | `5.5 / 10` | UE3 `GObjects` & `GNames`, grapple impulse vectors, squad ammo. |
| **Injustice: Gods Among Us** | 2.5D Fighter | Modified UE3 (x86) | **B** | `5.6 / 10` | Hitbox/hurtbox bounding boxes, Super Meter, frame recovery data. |
| **Euro Truck Simulator 2** | Vehicle Sim | SCS Prism3D (x64) | **B+** | `5.8 / 10` | Shared-memory telemetry (`scs-telemetry.dll`), speed limiter, economy. |
| **Assetto Corsa & GRID 2** | Racing Sim | Kunos C++ / EGO 3.0 | **B+** | `5.8 / 10` | Live physics shared memory (`acpmf_physics`), tire grip, KERS battery. |
| **Grand Theft Auto V Legacy** | Open-World Action | RAGE Engine (x64) | **B+** | `5.9 / 10` | `CPedFactory` (`WorldPtr`), `CReplayInterface`, Native Invoker. |
| **Just Cause 2 & 3 / Dying Light** | Parkour Sandbox | Avalanche 3.0 / Chrome 6 | **B+** | `6.0 / 10` | Grappling hook strength, wingsuit boost, parkour stamina, durability. |
| **Metro 2033 / Exodus & HITMAN 2** | FPS / Stealth Sim | 4A Engine / Glacier 2 | **B+** | `6.1 / 10` | Gas mask timers, `ZHitman5`/`ZActor` RTTI, suspicion timers. |
| **KovaaK's & Escape the Backrooms** | 3D Aim / Survival | Unreal Engine 4 (x64) | **A-** | `6.2 / 10` | Dumper-7 UE4 SDK, `UWorld -> Actors`, `FNamePool` entity ESP. |
| **Manor Lords / Palworld / PEAK** | Strategy / Survival | Unreal Engine 4 & 5 | **A-** | `6.3 / 10` | Regional wealth, `GWorld` traversal, Pal capture formulas, stamina. |
| **Aimlabs & Slime Rancher 2** | 3D Aim / Sandbox | Unity IL2CPP (x64) | **A** | `6.6 / 10` | Il2CppDumper, stripped native camera matrices, MinHook detours. |
| **PAYDAY 2 & Don't Starve Together** | Heist / Survival | Diesel 2.0 / Klei Lua | **A+** | `7.0 / 10` | SuperBLT C++ bridge, `lua_State*` / `luaL_loadbuffer`, `ThePlayer`. |
| **Civilization VI & SAO: HR** | Strategy / JRPG | Firaxis LORE / PhyreEngine | **A+** | `7.1 / 10` | Fog of War bitmasks, SP bar locks, Burst Gauge, skill cooldowns. |
| **Dragon Age: Inquisition** | Action RPG | EA Frostbite 3 (x64) | **A+** | `7.2 / 10` | `ClientGameContext`, `PlayerManager`, `TypeInfo` class reflection. |
| **Lineage 2 Chronicle 2** | Protocol Lab | Modified UE2 + Blowfish | **SS-** | `8.3 / 10` | `L2.exe` packet serialization, Blowfish/RSA exchange, study server. |
| **osu! (Offline Framework)** | Rhythm Game | .NET C# + Native | **SS-** | `8.4 / 10` | `.osr` LZMA replay format, cursor smoothing math, audio offset timers. |

</details>

<details>
<summary><strong>Software, File Formats & Binary Auditing Arsenal (23 suites)</strong></summary>

| Target Program / Suite | Category | Stack | Tier | Difficulty | Auditing Objective |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **In-Repo Crackmes 01 to 08** | Crackme Dojo | x64 C++20 | **F+ to SSS-** | `0.7-9.2` | Stack strings, keygens, ROL/XOR, `.dat` structs, anti-debug, VM, MBA, Z3. |
| **HxD / Notepad++** | Editors | Win32/x64 (`Scintilla.dll`) | **E-** | `1.5 / 10` | Win32 `SendMessageW` IDs, Scintilla buffer pointers, plugin exports. |
| **7-Zip (`7z.exe`)** | Archiver | Native C/C++ | **D-** | `2.6 / 10` | `.7z` signature header (`37 7A BC AF 27 1C`), CRC32, LZMA2 structs. |
| **WinRAR (`rar.exe`)** | Archive Audit | Native C++ | **D** | `3.0 / 10` | RAR5 magic headers (`52 61 72 21`), `DialogBoxParamW` evaluation flow. |
| **IOLI Crackme Suite (`0x00`-`0x09`)** | Academic RE | x86 ELF / PE | **D+** | `3.3 / 10` | 10-level control-flow and keygenning ladder in Ghidra/IDA. |
| **CMU CS:APP Bomb Lab** | Systems Benchmark | x86_64 ELF / C | **C-** | `3.9 / 10` | 6 assembly phases (strings, loops, switch tables, recursion, lists, BST). |
| **ILSpy / dnSpy .NET Crackmes** | Managed CLI | .NET CLR IL | **C** | `4.2 / 10` | Decompiling CIL opcodes, StrongName removal, Harmony patching. |
| **KeePass 2.x (`KDBX v4`)** | Password Vault | .NET + Crypto | **C+** | `4.7 / 10` | KDBX 4.0 binary header, Argon2d params, `ProtectedBinary` XORing. |
| **SQLite3 (`sqlite3.dll`)** | Embedded DB | ANSI C (x64) | **B-** | `5.1 / 10` | 100-byte header, B-Tree pages, VDBE bytecode VM (`sqlite3VdbeExec`). |
| **PuTTY & WinSCP** | SSH Client | Win32/x64 C/C++ | **B** | `5.5 / 10` | In-memory SSH session keys, PPKv3 structs, cleartext `send`/`recv` hooks. |
| **VLC & FFmpeg (`libavcodec`)** | Media Codecs | x64 C/C++ + AVX2 | **B+** | `5.9 / 10` | MP4/MKV `moov`/`trak` container parsers and SIMD decode loops. |
| **Sysinternals Suite** | Windows Internals | Win32 + Kernel | **A-** | `6.3 / 10` | Undocumented `ntdll.dll` (`NtQuerySystemInformation`) calls. |
| **Wireshark (`libwireshark`)** | Protocol Analyzer | x64 C + Lua | **A** | `6.7 / 10` | Dissector registration tables and custom game protocol dissectors. |
| **UPX & PE/ELF Packers** | Compression | Assembly stubs | **A+** | `7.1 / 10` | Tail-jump tracing to OEP, process dumping, Scylla IAT rebuild. |
| **Blender / Godot Core** | 3D Engines | x64 C++ | **S-** | `7.5 / 10` | `.blend` `SDNA` struct serialization and Godot `ClassDB` reflection. |
| **PyInstaller / Electron** | Packaged Runtimes | Python C-API / V8 | **S** | `7.8 / 10` | CArchive `.pyc` extraction, magic header repair, V8 `.jsc` snapshots. |
| **QEMU / Unicorn (`TCG`)** | Emulators & JITs | x64 C | **S+** | `8.1 / 10` | Lifting guest ARM/MIPS blocks into host x86_64 machine code. |
| **OpenSSL & libsodium** | Crypto Primitives | x64 C + ASM | **SS-** | `8.4 / 10` | AES-NI (`aesenc`), SHA-256 constants, ChaCha20 quarter-rounds. |
| **FLARE-On CTF (Ch. 1-6)** | Annual RE Contest | PE / .NET / VM | **SS** | `8.7 / 10` | Multi-stage encodings, API hashing, and custom PE loaders. |
| **VMProtect / Themida Labs** | Commercial Protectors | Virtualized x64 | **SS+** | `9.0 / 10` | Tracing `VM_Enter`, devirtualizing handlers, recovering stolen OEP. |
| **Triton / Miasm / angr** | DBI & SMT | Python / C++ | **SSS-** | `9.3 / 10` | Symbolic path exploration, dynamic taint, and MBA simplification. |
| **Linux KVM / memflow / WDK** | Hypervisor & Ring-0 | Rust / C | **SSS** | `9.6 / 10` | Out-of-VM CR3 -> PML4 page-table walking and IOCTL drivers. |
| **Ghidra SLEIGH / Remill** | Decompiler & IR | Java / C++ LLVM | **SSS++** | `10.0 / 10` | Custom CPU `.slaspec` definitions and lifting VM bytecode to LLVM IR. |

</details>

<details>
<summary><strong>The 6-Stage Reverse Engineering Skill Tree</strong></summary>

1. **Memory Fundamentals & Dynamic Scanning:** Virtual memory pages, `Byte`/`Int16`/`Int32`/`Float`/`Double`/Bitmasks, static vs dynamic heap addresses, multi-level pointers, hardware breakpoints, Auto Assembler, and AOB scanning.
2. **CPU Architecture & x86/x64 Assembly:** General registers (`RAX` to `R15`), `RFLAGS`, stack alignment, calling conventions (`__cdecl`, `__stdcall`, `__thiscall`, Microsoft x64, System V AMD64), `XMM` SIMD registers, Ghidra/IDA, and x64dbg.
3. **External Tooling & Trainers (Win32 API):** `CreateToolhelp32Snapshot`, `OpenProcess`, `ReadProcessMemory` / `WriteProcessMemory`, `VirtualProtectEx`, and pointer chain resolution ([`external_memory_trainer.cpp`](./Tools_and_Scripts/01_External_Trainer_Template/external_memory_trainer.cpp)).
4. **Internal DLL Injection & Hooking:** `DllMain` lifecycle ([`dllmain_internal_hook.cpp`](./Tools_and_Scripts/03_Internal_DLL_Skeleton/dllmain_internal_hook.cpp)), `LoadLibraryA` / manual mapping, trampoline detours (MinHook), and C++ VMT swapping.
5. **Engine Internals & SDK Generation:** ReClass.NET, C++ RTTI (`type_info`), Unity Mono (dnSpyEx, BepInEx/Harmony), Unity IL2CPP (Il2CppDumper), and Unreal Engine 4/5 (`GWorld`, `FNamePool`, Dumper-7).
6. **3D Math & Graphics API Hooking:** 3D vectors, Euler Pitch/Yaw/Roll ([`w2s_math_lab.hpp`](./Tools_and_Scripts/02_3D_Math_and_W2S_Lib/w2s_math_lab.hpp)), 4x4 View-Projection WorldToScreen, and DX9/DX11/OpenGL/Vulkan Dear ImGui overlays.

</details>

<details>
<summary><strong>Complete Reverse Engineering Toolbox</strong></summary>

| Category | Primary Tools | Purpose |
| :--- | :--- | :--- |
| **Memory Scanners** | Cheat Engine 7.5+, CrySearch, PINCE (Linux) | Dynamic memory scanning, pointer maps, Auto Assembler |
| **Dynamic Debuggers** | x64dbg / x32dbg, WinDbg Preview, GDB (`pwndbg`) | Step-by-step execution, hardware breakpoints, tracing |
| **Static Disassemblers** | Ghidra, IDA Pro / Free, Binary Ninja | Decompilation to C pseudocode, CFG analysis, XREFs, RTTI |
| **Class Reconstruction** | ReClass.NET | Live C++ structure and VMT reconstruction |
| **.NET & Unity** | dnSpyEx, ILSpy, Il2CppDumper, BepInEx / Harmony | C# decompilation, IL patching, IL2CPP metadata recovery |
| **Unreal Engine** | Dumper-7, UESDK, FModel, UAssetGUI | Automated SDK generation (`GObjects`, `GNames`, `GWorld`) |
| **PE/ELF & Process** | System Informer, PE-bear, Detect It Easy, Scylla | Headers, sections, handles, entropy, IAT reconstruction |
| **Symbolic & DBI** | Z3 Theorem Prover, angr, Triton, Frida | Constraint solving, MBA simplification, dynamic hooks |
| **C++ Development** | Visual Studio 2022 (MSVC), MinHook, Dear ImGui | Internal DLLs, trampoline hooks, local debug overlays |

</details>

---

## Community & Custom Targets (5-Axis Rubric)

Add custom offline games or software targets in [`data/custom_targets.json`](./data/custom_targets.json) (or run `python Tools_and_Scripts/rpg_manager.py --add-target`) and sync with `.\update_progress.bat`. Scores and tiers are computed automatically from 5 architectural axes.

<!-- CUSTOM_TARGETS_START -->
| Status | Computed Tier | Rubric Score | Category | Target Title | Engine / Arch | Quest Objective |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| - [ ] | **E+** | `2.2 / 10` | Game | **Balatro (Offline Deckbuilder)** | LÖVE 2D Framework (LuaJIT + C++) | Unpack the LÖVE2D archive appended to `Balatro.exe`, inspect Lua state variables (`G.GAME.dollars`, `G.GAME.chips`), and hook chip multiplier scoring. |
| - [ ] | **C+** | `4.5 / 10` | Software | **KeePass 2.x (KDBX v4 Vault Format Audit)** | .NET CLR / Custom KDBX Binary Container | Audit how `KeePass.exe` parses the KDBX 4.0 binary header, Argon2d/AES-256-CBC key derivation parameters, and DPAPI protected in-memory strings (`ProtectedBinary`). |
<!-- CUSTOM_TARGETS_END -->

---

## License

Released under the **MIT License**. See [LICENSE](./LICENSE) for details.
