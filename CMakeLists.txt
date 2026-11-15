cmake_minimum_required(VERSION 3.16)
project(ReDojo LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)

# ============================================================================
# OPSEC & Privacy Compiler/Linker Hardening
# Strips local OS usernames/paths (C:\Users\<user>\...) & timestamps from PEs
# ============================================================================
if(MSVC)
    add_compile_options(/Brepro "/d1trimfile:${CMAKE_SOURCE_DIR}/")
    add_link_options(/INCREMENTAL:NO /Brepro /PDBALTPATH:%_PDB%)
elseif(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    add_compile_options(
        "-ffile-prefix-map=${CMAKE_SOURCE_DIR}=."
        "-fdebug-prefix-map=${CMAKE_SOURCE_DIR}=."
    )
endif()

# Course Solutions (10 Progressive Game Hacking Labs)
add_executable(lab01_static_scalars       Course_Solutions/Lab01_Static_Scalars/lab01_static_scalars.cpp)
add_executable(lab02_datatypes_bitmasks   Course_Solutions/Lab02_Data_Types_and_Bitmasks/lab02_datatypes_bitmasks.cpp)
add_executable(lab03_grid_minesweeper     Course_Solutions/Lab03_2D_Arrays_and_Structures/lab03_grid_minesweeper.cpp)
add_executable(lab04_pointer_chains       Course_Solutions/Lab04_MultiLevel_Pointers/lab04_pointer_chains.cpp)
add_executable(lab05_code_injection       Course_Solutions/Lab05_Code_Injection_and_NOP/lab05_code_injection.cpp)
add_executable(lab06_shared_code          Course_Solutions/Lab06_Shared_Code_Disambiguation/lab06_shared_code.cpp)
add_executable(lab07_vtable_reclass       Course_Solutions/Lab07_ReClass_and_VMT_Hooking/lab07_vtable_reclass.cpp)
add_executable(lab08_3d_w2s_simulator     Course_Solutions/Lab08_3D_Math_and_WorldToScreen/lab08_3d_w2s_simulator.cpp)
add_executable(lab09_internal_hook_target Course_Solutions/Lab09_Internal_DLL_and_Hooks/lab09_internal_hook_target.cpp)
add_executable(lab10_integrity_boss       Course_Solutions/Lab10_Integrity_and_AntiTamper_Boss/lab10_integrity_boss.cpp)

# Output names expected by Game_Hacking/Dojo_Labs_Reference.CT (aobscanmodule / module+offset).
set_target_properties(lab04_pointer_chains PROPERTIES OUTPUT_NAME lab04_multilevel_pointers)
set_target_properties(lab06_shared_code    PROPERTIES OUTPUT_NAME lab06_shared_code_filter)

# Crackmes and CTF (8 Progressive Keygenning & De-Obfuscation Targets)
add_executable(crackme01_strings          Crackmes_and_CTF/01_Apprentice_Gate/crackme01_strings.cpp)
add_executable(crackme02_serial_math      Crackmes_and_CTF/02_Mathematical_Lock/crackme02_serial_math.cpp)
add_executable(crackme03_xor_rol          Crackmes_and_CTF/03_XOR_and_Rol_Cipher/crackme03_xor_rol.cpp)
add_executable(crackme04_binary_license   Crackmes_and_CTF/04_Struct_License_File/crackme04_binary_license.cpp)
add_executable(crackme05_antidebug        Crackmes_and_CTF/05_AntiDebug_Sentinel/crackme05_antidebug.cpp)
add_executable(crackme06_bytecode_vm      Crackmes_and_CTF/06_Custom_Stack_VM/crackme06_bytecode_vm.cpp)
add_executable(crackme07_cff_mba          Crackmes_and_CTF/07_Control_Flow_Maze_and_MBA/crackme07_cff_mba.cpp)
add_executable(crackme08_z3_symbolic      Crackmes_and_CTF/08_Symbolic_Execution_Vault/crackme08_z3_symbolic.cpp)

# Tools and Scripts
if(WIN32)
    add_executable(external_memory_trainer Tools_and_Scripts/01_External_Trainer_Template/external_memory_trainer.cpp)
    add_library(internal_hook_lab09 SHARED Tools_and_Scripts/03_Internal_DLL_Skeleton/dllmain_internal_hook.cpp)
endif()

# ============================================================================
# Autocheck for new labs (docs/lab_plan.md, section 3):
#   build -> reference solution passes -> wrong input fails
#   cmake -S . -B build -G "Visual Studio 17 2022" -A x64
#   cmake --build build --config Release --parallel
#   ctest --test-dir build -C Release --output-on-failure
# Code style of new labs: Allman braces, Tools_and_Scripts/lab_template/.clang-format
# ============================================================================
enable_testing()
include(cmake/DojoLab.cmake)
include(cmake/DojoDotnet.cmake)
add_test(NAME dojo_runner_selftest COMMAND ${Python3_EXECUTABLE} -I ${DOJO_LAB_RUNNER} selftest)
set_tests_properties(dojo_runner_selftest PROPERTIES LABELS "lab")

# Third-party: Lua 5.4.9 (unmodified, MIT) for the Lua labs - third_party/lua/README.md
add_subdirectory(third_party/lua)

# New labs: one dojo_add_lab(...) per lab, in plan order.
dojo_add_lab(ID lab11 TARGET lab11_integer_widths DIR Course_Solutions/Lab11_Integer_Widths
             SOURCE   Course_Solutions/Lab11_Integer_Widths/lab11_integer_widths.cpp
             SELFTEST Course_Solutions/Lab11_Integer_Widths/check/lab11_selftest.cpp)
dojo_add_lab(ID lab12 TARGET lab12_double_fuzzy DIR Course_Solutions/Lab12_Double_and_Fuzzy_Scan
             SOURCE   Course_Solutions/Lab12_Double_and_Fuzzy_Scan/lab12_double_fuzzy.cpp
             SELFTEST Course_Solutions/Lab12_Double_and_Fuzzy_Scan/check/lab12_selftest.cpp)
dojo_add_lab(ID lab13 TARGET lab13_strings DIR Course_Solutions/Lab13_Strings_in_Memory
             SOURCE   Course_Solutions/Lab13_Strings_in_Memory/lab13_strings.cpp
             SELFTEST Course_Solutions/Lab13_Strings_in_Memory/check/lab13_selftest.cpp)
dojo_add_lab(ID cm09 TARGET crackme09_mirror DIR Crackmes_and_CTF/09_Mirror_Gate
             SOURCE   Crackmes_and_CTF/09_Mirror_Gate/crackme09_mirror.cpp)
dojo_add_lab(ID lab15 TARGET lab15_fixed_point DIR Course_Solutions/Lab15_Fixed_Point
             SOURCE   Course_Solutions/Lab15_Fixed_Point/lab15_fixed_point.cpp
             SELFTEST Course_Solutions/Lab15_Fixed_Point/check/lab15_selftest.cpp)
dojo_add_lab(ID lab16 TARGET lab16_array_of_structs DIR Course_Solutions/Lab16_Array_of_Structs
             SOURCE   Course_Solutions/Lab16_Array_of_Structs/lab16_array_of_structs.cpp
             SELFTEST Course_Solutions/Lab16_Array_of_Structs/check/lab16_selftest.cpp)
dojo_add_lab(ID lab17 TARGET lab17_nested_padding DIR Course_Solutions/Lab17_Nested_Structs_and_Padding
             SOURCE   Course_Solutions/Lab17_Nested_Structs_and_Padding/lab17_nested_padding.cpp
             SELFTEST Course_Solutions/Lab17_Nested_Structs_and_Padding/check/lab17_selftest.cpp)
dojo_add_lab(ID lab18 TARGET lab18_lazy_singleton DIR Course_Solutions/Lab18_Lazy_Singleton
             SOURCE   Course_Solutions/Lab18_Lazy_Singleton/lab18_lazy_singleton.cpp
             SELFTEST Course_Solutions/Lab18_Lazy_Singleton/check/lab18_selftest.cpp)
dojo_add_lab(ID lab19 TARGET lab19_pointer_scan DIR Course_Solutions/Lab19_Pointer_Scan_Restarts
             SOURCE   Course_Solutions/Lab19_Pointer_Scan_Restarts/lab19_pointer_scan.cpp)
dojo_add_lab(ID cm10 TARGET crackme10_checksum_serial DIR Crackmes_and_CTF/10_Checksum_Serial
             SOURCE   Crackmes_and_CTF/10_Checksum_Serial/crackme10_checksum_serial.cpp)
dojo_add_lab(ID cm11 TARGET crackme11_courier_satchel DIR Crackmes_and_CTF/11_Courier_Satchel
             SOURCE   Crackmes_and_CTF/11_Courier_Satchel/crackme11_courier_satchel.cpp)
dojo_add_lab(ID cm12 TARGET crackme12_guild_charter DIR Crackmes_and_CTF/12_Guild_Charter
             SOURCE   Crackmes_and_CTF/12_Guild_Charter/crackme12_guild_charter.cpp)
dojo_add_lab(ID cm13 TARGET crackme13_archivist_letters DIR Crackmes_and_CTF/13_Archivist_Letters
             SOURCE   Crackmes_and_CTF/13_Archivist_Letters/crackme13_archivist_letters.cpp)
dojo_add_lab(ID cm14 TARGET crackme14_signal_tower DIR Crackmes_and_CTF/14_Signal_Tower
             SOURCE   Crackmes_and_CTF/14_Signal_Tower/crackme14_signal_tower.cpp)
dojo_add_lab(ID lab32 TARGET lab32_shadow_vmt DIR Course_Solutions/Lab32_Shadow_VMT
             SOURCE   Course_Solutions/Lab32_Shadow_VMT/lab32_shadow_vmt.cpp
             SELFTEST Course_Solutions/Lab32_Shadow_VMT/check/lab32_selftest.cpp)
dojo_add_lab(ID cm17 TARGET crackme17_register_vm DIR Crackmes_and_CTF/17_Register_VM
             SOURCE   Crackmes_and_CTF/17_Register_VM/crackme17_register_vm.cpp)
dojo_add_lab(ID lab54 TARGET lab54_emulator DIR Course_Solutions/Lab54_Emulator_Guest_RAM
             SOURCE   Course_Solutions/Lab54_Emulator_Guest_RAM/lab54_emulator.cpp
             SELFTEST Course_Solutions/Lab54_Emulator_Guest_RAM/check/lab54_selftest.cpp)
dojo_add_lab(ID lab45 TARGET lab45_name_pool DIR Course_Solutions/Lab45_MiniUE_Name_Pool
             SOURCE   Course_Solutions/Lab45_MiniUE_Name_Pool/lab45_name_pool.cpp
             SELFTEST Course_Solutions/Lab45_MiniUE_Name_Pool/check/lab45_selftest.cpp)
dojo_add_lab(ID lab52 TARGET lab52_embedded_lua DIR Course_Solutions/Lab52_Embedded_Lua
             SOURCE   Course_Solutions/Lab52_Embedded_Lua/lab52_embedded_lua.cpp
             SELFTEST Course_Solutions/Lab52_Embedded_Lua/check/lab52_selftest.cpp
             LIBS lua54
             LABELS windows)
dojo_add_dotnet_lab(ID lab39 DIR Course_Solutions/Lab39_DotNet_Decompile PROJECT game/Lab39.csproj
                    ASSEMBLY Lab39)
dojo_add_lab(ID cm16 TARGET crackme16_z3_lock DIR Crackmes_and_CTF/16_Z3_Constraint_Lock
             SOURCE   Crackmes_and_CTF/16_Z3_Constraint_Lock/crackme16_z3_lock.cpp
             LABELS z3)
dojo_add_lab(ID lab26 TARGET lab26_save_ledger DIR Course_Solutions/Lab26_Save_Ledger
             SOURCE   Course_Solutions/Lab26_Save_Ledger/lab26_save_ledger.cpp
             SELFTEST Course_Solutions/Lab26_Save_Ledger/check/lab26_selftest.cpp)
dojo_add_lab(ID lab35 TARGET lab35_name_census DIR Course_Solutions/Lab35_Name_Hash
             SOURCE   Course_Solutions/Lab35_Name_Hash/lab35_name_census.cpp
             SELFTEST Course_Solutions/Lab35_Name_Hash/check/lab35_selftest.cpp)
dojo_add_lab(ID lab36 TARGET lab36_pak_archive DIR Course_Solutions/Lab36_Pak_Archive
             SOURCE   Course_Solutions/Lab36_Pak_Archive/lab36_pak_archive.cpp
             SELFTEST Course_Solutions/Lab36_Pak_Archive/check/lab36_selftest.cpp)
dojo_add_lab(ID lab42 TARGET lab42_view_matrix DIR Course_Solutions/Lab42_View_Matrix
             SOURCE   Course_Solutions/Lab42_View_Matrix/lab42_view_matrix.cpp
             SELFTEST Course_Solutions/Lab42_View_Matrix/check/lab42_selftest.cpp)
dojo_add_lab(ID lab49 TARGET lab49_detour_hook DIR Course_Solutions/Lab49_Detour_Hook
             SOURCE   Course_Solutions/Lab49_Detour_Hook/lab49_detour_hook.cpp
             SELFTEST Course_Solutions/Lab49_Detour_Hook/check/lab49_selftest.cpp
             LABELS windows)
dojo_add_lab(ID cm19 TARGET crackme19_crooked_corridor DIR Crackmes_and_CTF/19_Anti_Disassembly
             SOURCE   Crackmes_and_CTF/19_Anti_Disassembly/crackme19_crooked_corridor.cpp)
dojo_add_lab(ID lab23 TARGET lab23_linked_list DIR Course_Solutions/Lab23_Linked_List
             SOURCE   Course_Solutions/Lab23_Linked_List/lab23_linked_list.cpp
             SELFTEST Course_Solutions/Lab23_Linked_List/check/lab23_selftest.cpp)
dojo_add_lab(ID lab24 TARGET lab24_bit_fields DIR Course_Solutions/Lab24_Bit_Fields
             SOURCE   Course_Solutions/Lab24_Bit_Fields/lab24_bit_fields.cpp
             SELFTEST Course_Solutions/Lab24_Bit_Fields/check/lab24_selftest.cpp)
dojo_add_lab(ID lab25 TARGET lab25_physics DIR Course_Solutions/Lab25_Physics
             SOURCE   Course_Solutions/Lab25_Physics/lab25_physics.cpp
             SELFTEST Course_Solutions/Lab25_Physics/check/lab25_selftest.cpp)
dojo_add_lab(ID lab21 TARGET lab21_stable_aob DIR Course_Solutions/Lab21_Stable_AOB
             SOURCE   Course_Solutions/Lab21_Stable_AOB/lab21_stable_aob.cpp)
dojo_add_lab(ID lab22 TARGET lab22_ce_lua_script DIR Course_Solutions/Lab22_CE_Lua_Script
             SOURCE   Course_Solutions/Lab22_CE_Lua_Script/lab22_ce_lua_script.cpp
             SELFTEST Course_Solutions/Lab22_CE_Lua_Script/check/lab22_selftest.cpp
             LIBS lua54
             LABELS windows)
