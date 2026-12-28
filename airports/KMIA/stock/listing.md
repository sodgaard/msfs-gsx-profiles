# KMIA Miami International – GSX Profile for Stock MSFS 2024

**v1.0.0 · MSFS 2024 · GSX Pro Profiles**

## AI disclosure

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

## Description

This GSX Pro profile adjusts the parking class and maximum wingspan at 52 positions on the stock Miami International layout (KMIA).

Try Gate 63 first for a widebody. Keep the adjoining stands clear at Gate 100. Use the numeric stand IDs shown by MSFS.

- Gate medium · 36 m · Gate 48, Gate 49, Gate 50, Gate 51, Gate 52, Gate 53, Gate 54, Gate 59, Gate 60, Gate 61, Gate 62, Gate 80, Gate 81, Gate 82, Gate 83, Gate 84, Gate 85, Gate 86, Gate 87, Gate 88, Gate 89, Gate 90, Gate 91, Gate 92, Gate 93, Gate 94, Gate 95, Gate 96, Gate 97, Gate 98, Gate 99, Gate 101, Gate 102, Gate 103, Gate 104, Gate 105, Gate 106, Gate 107, Gate 108, Gate 109, Gate 112, Gate 113, Gate 114, Gate 115, Gate 116, Gate 129, Gate 130, Gate 131, Gate 132, Gate 147
- Gate heavy · 65 m · Gate 63, Gate 100

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Gate 63. The editor confirmed Gate 63 (Gate heavy, 65 m), Gate 100 (Gate heavy, 65 m), Gate 99 (Gate medium, 36 m). Check the left wing and nose in the terminal recess at Gate 63. We saw no obvious contact from the second angle. SimConnect logged UNRECOGNIZED_ID during startup before the airport loaded. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

## Requirements

Use GSX Pro with the stock MSFS 2024 KMIA layout only. Disable other KMIA profiles and replacement airport scenery. No online handler is required.

## Installation

1. Close MSFS and Couatl.
2. Back up any other KMIA profile and companion scripts outside the GSX folder.
3. Extract the ZIP and copy only kmia-stock-msfs2024.ini to %APPDATA%\Virtuali\GSX\MSFS.
4. Restart MSFS 2024. To revert, close both programs, remove this INI and restore your backup.

## Limitations

These wingspan limits are estimates for flight simulation. Check nearby aircraft, buildings and vehicles before moving. GSX does not reserve neighbouring stands. The World Map may still show the original sizes. The profile leaves parking coordinates, headings, jetways and pushback routes unchanged.
