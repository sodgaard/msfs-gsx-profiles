# MKJP Kingston Norman Manley International – GSX Profile for Stock MSFS 2024

**v1.0.0 · MSFS 2024 · GSX Pro Profiles**

## AI disclosure

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

## Description

This GSX Pro profile adjusts the parking class and maximum wingspan at 4 positions on the stock Kingston Norman Manley International layout (MKJP).

Try Gate 16 with 15 and 17 clear. Verify the jetway and the adjacent service road before docking.

- Gate medium · 52 m · Gate 14, Gate 15, Gate 22
- Gate heavy · 65 m · Gate 16

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Gate 16. The editor confirmed Gate 16 (Gate heavy, 65 m), Gate 15 (Gate medium, 52 m). The wings appeared clear at Gate 16 with the adjacent positions free. The 65 m limit exceeds the distance to the nearest stand centre. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

## Requirements

Use GSX Pro with the stock MSFS 2024 MKJP layout only. Disable other MKJP profiles and replacement airport scenery. No online handler is required.

## Installation

1. Close MSFS and Couatl.
2. Back up any other MKJP profile and companion scripts outside the GSX folder.
3. Extract the ZIP and copy only mkjp-stock-msfs2024.ini to %APPDATA%\Virtuali\GSX\MSFS.
4. Restart MSFS 2024. To revert, close both programs, remove this INI and restore your backup.

## Limitations

These wingspan limits are estimates for flight simulation. Check nearby aircraft, buildings and vehicles before moving. GSX does not reserve neighbouring stands. The World Map may still show the original sizes. The profile leaves parking coordinates, headings, jetways and pushback routes unchanged.
