# SVMI Caracas Simon Bolivar International – GSX Profile for Stock MSFS 2024

**v1.0.0 · MSFS 2024 · GSX Pro Profiles**

## AI disclosure

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

## Description

This GSX Pro profile adjusts the parking class and maximum wingspan at 14 positions on the stock Caracas Simon Bolivar International layout (SVMI).

Try Gate 12 first for a widebody. Leave its neighbours clear. The smaller 26 to 30 positions remain unchanged.

- Gate medium · 36 m · Gate 1, Gate 2, Gate 4, Gate 8, Gate 9, Gate 25, Gate 31, Gate 32, Gate 33
- Gate heavy · 65 m · Gate 6, Gate 11, Gate 12, Gate 13, Gate 14

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Gate 12. The editor confirmed Gate 12 (Gate heavy, 65 m), Gate 9 (Gate medium, 36 m). There was no visible contact with the terminal or adjacent jetways at Gate 12. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

## Requirements

Use GSX Pro with the stock MSFS 2024 SVMI layout only. Disable other SVMI profiles and replacement airport scenery. No online handler is required.

## Installation

1. Close MSFS and Couatl.
2. Back up any other SVMI profile and companion scripts outside the GSX folder.
3. Extract the ZIP and copy only svmi-stock-msfs2024.ini to %APPDATA%\Virtuali\GSX\MSFS.
4. Restart MSFS 2024. To revert, close both programs, remove this INI and restore your backup.

## Limitations

These wingspan limits are estimates for flight simulation. Check nearby aircraft, buildings and vehicles before moving. GSX does not reserve neighbouring stands. The World Map may still show the original sizes. The profile leaves parking coordinates, headings, jetways and pushback routes unchanged.
