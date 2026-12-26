# CYYZ Toronto Pearson International – GSX Profile for Stock MSFS 2024

**v1.0.0 · MSFS 2024 · GSX Pro Profiles**

## AI disclosure

AI assisted with the stock parking comparison, simulation limits, INI generation, validation and documentation. Stand IDs and positions came from MSFS 2024 via SimConnect.

## Description

This GSX Pro profile adjusts the parking type and maximum wingspan at 51 positions at the stock Toronto Pearson International airport (CYYZ). It preserves the MSFS parking numbers, locations and headings.

Start with Gate 177 for an A330-900. Keep 176 and 178 clear. The 65 m settings are alternatives, especially 173 through 177 and 522/523. Avoid adjacent widebodies. Gate 30C already has a 36 m radius and is left unchanged. Match each prefix and suffix exactly.

- Gate heavy, 65 m — Gate 173, Gate 174, Gate 175, Gate 176, Gate 177, Gate 31C, Gate 35C, Gate 36C, Gate 522, Gate 523
- Gate medium, 52 m — Gate 124A, Gate 137A, Gate 139A, Gate 140A, Gate 167A, Gate 169, Gate 170, Gate 171, Gate 172, Gate 178, Gate 179, Gate 180, Gate 181, Gate 32C, Gate 34C, Gate 529
- Gate medium, 36 m — Gate 12B, Gate 13B, Gate 14B, Gate 19B, Gate 20B, Gate 24C, Gate 25C, Gate 26C, Gate 27C, Gate 29C, Gate 37C, Gate 120A, Gate 122A, Gate 126A, Gate 131A, Gate 133A, Gate 138A, Gate 142A, Gate 191, Gate 524, Gate 525, Gate 526
- Gate medium, 36 m — Gate B 9B, Gate B 10A, Gate B 10B

## Simulator checks

GSX Pro 4.1.3 loaded this profile in MSFS 2024 build 1.9.37.0. The editor confirmed Gate 177 (Gate Heavy, 65 m), Gate 171 (Gate Medium, 52 m), Gate 122A (Gate Medium, 36 m) and Gate B 9B (Gate Medium, 36 m). We checked the apron and service menu with a parked Headwind A330-900neo at Gate 177. Couatl logged a JETWAY_DATA warning on return to the menu. Jetway reach and operation remain unverified. We did not run services, test docking or measure clearance with adjacent traffic.

## Requirements

GSX Pro and the stock MSFS 2024 CYYZ layout. Do not combine with replacement airport scenery or another CYYZ profile. No online handler is required.

## Installation

1. Close MSFS and Couatl.
2. Move any existing CYYZ profile and companion files outside the GSX folder as a backup.
3. Extract the ZIP and copy only cyyz-stock-msfs2024.ini to `%APPDATA%\Virtuali\GSX\MSFS`.
4. Restart MSFS 2024 and select a CYYZ position in GSX. To revert, close both programs, remove this INI and restore your backup.

## Limitations

Allow extra space at adjacent stands 173/174, 175/176 and 522/523, and around 31C, 35C and 36C. Match the gate prefix and suffix exactly.
The limits are simulation estimates. Check wingtip, terminal and vehicle clearance with the aircraft you fly. GSX does not reserve adjacent stands. The World Map may still display the original size. No jetways, pushback routes or ground vehicles are added. For flight simulation only.
