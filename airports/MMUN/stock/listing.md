# MMUN Cancun International – GSX Profile for Stock MSFS 2024

**v1.0.0 · MSFS 2024 · GSX Pro Profiles**

## AI disclosure

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

## Description

This GSX Pro profile adjusts the parking class and maximum wingspan at 28 positions on the stock Cancun International layout (MMUN).

Try Gate 39 for a widebody with 38 and 40 clear. The W gates use separate IDs. Gate 33 and W2/W3 retain stock limits.

- Gate medium · 36 m · Gate 14, Gate 15, Gate 21, Gate 22, Gate 34, Gate 35, Gate 36, Gate 41, Gate 43
- Gate medium · 36 m · Gate W 1, Gate W 4, Gate W 5, Gate W 6, Gate W 7, Gate W 8, Gate W 9, Gate W 10, Gate W 11, Gate W 12
- Gate medium · 52 m · Gate 16, Gate 17, Gate 18, Gate 19, Gate 20, Gate 37, Gate 38, Gate 40
- Gate heavy · 65 m · Gate 39

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Gate 39. The editor confirmed Gate 39 (Gate heavy, 65 m), Gate 38 (Gate medium, 52 m), Gate 14 (Gate medium, 36 m), Gate W 1 (Gate medium, 36 m). Gates 38 and 40 were empty during the check at 39. Allow for the widebody wingspan before using either neighbour. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

## Requirements

Use GSX Pro with the stock MSFS 2024 MMUN layout only. Disable other MMUN profiles and replacement airport scenery. No online handler is required.

## Installation

1. Close MSFS and Couatl.
2. Back up any other MMUN profile and companion scripts outside the GSX folder.
3. Extract the ZIP and copy only mmun-stock-msfs2024.ini to %APPDATA%\Virtuali\GSX\MSFS.
4. Restart MSFS 2024. To revert, close both programs, remove this INI and restore your backup.

## Limitations

These wingspan limits are estimates for flight simulation. Check nearby aircraft, buildings and vehicles before moving. GSX does not reserve neighbouring stands. The World Map may still show the original sizes. The profile leaves parking coordinates, headings, jetways and pushback routes unchanged.
