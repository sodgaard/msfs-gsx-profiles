# MDSD Santo Domingo Las Americas International – GSX Profile for Stock MSFS 2024

**v1.0.0 · MSFS 2024 · GSX Pro Profiles**

## AI disclosure

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

## Description

This GSX Pro profile adjusts the parking class and maximum wingspan at 9 positions on the stock Santo Domingo Las Americas International layout (MDSD).

Try P11 or P14 for a widebody. Leave adjacent positions vacant. L4 and L7 remain ramps.

- Gate medium · 36 m · Gate L 1, Gate L 2, Gate L 3, Gate L 5, Gate L 6
- Gate heavy · 65 m · Gate P 11, Gate P 14, Gate P 16, Gate P 18

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Gate P 11. The editor confirmed Gate P 11 (Gate heavy, 65 m), Gate L 1 (Gate medium, 36 m). At P 11 the nose was close to the parked jetway and the wingtips extended beyond the painted lines. Check adjacent traffic. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

## Requirements

Use GSX Pro with the stock MSFS 2024 MDSD layout only. Disable other MDSD profiles and replacement airport scenery. No online handler is required.

## Installation

1. Close MSFS and Couatl.
2. Back up any other MDSD profile and companion scripts outside the GSX folder.
3. Extract the ZIP and copy only mdsd-stock-msfs2024.ini to %APPDATA%\Virtuali\GSX\MSFS.
4. Restart MSFS 2024. To revert, close both programs, remove this INI and restore your backup.

## Limitations

These wingspan limits are estimates for flight simulation. Check nearby aircraft, buildings and vehicles before moving. GSX does not reserve neighbouring stands. The World Map may still show the original sizes. The profile leaves parking coordinates, headings, jetways and pushback routes unchanged.
