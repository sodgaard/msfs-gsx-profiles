# SEQM Quito Mariscal Sucre International – GSX Profile for Stock MSFS 2024

**v1.0.0 · MSFS 2024 · GSX Pro Profiles**

## AI disclosure

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

## Description

This GSX Pro profile adjusts the parking class and maximum wingspan at 2 positions on the stock Quito Mariscal Sucre International layout (SEQM).

Choose Parking 15 first or Parking 12 for a widebody. Select Parking in GSX even though these positions are gate type.

- Gate heavy · 65 m · Parking 12, Parking 15

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Parking 15. The editor confirmed Parking 15 (Gate heavy, 65 m), Parking 12 (Gate heavy, 65 m). At Parking 15 the right wing approached the apron edge and the jetway was on the left. Both positions use Parking IDs in the simulator. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

## Requirements

Use GSX Pro with the stock MSFS 2024 SEQM layout only. Disable other SEQM profiles and replacement airport scenery. No online handler is required.

## Installation

1. Close MSFS and Couatl.
2. Back up any other SEQM profile and companion scripts outside the GSX folder.
3. Extract the ZIP and copy only seqm-stock-msfs2024.ini to %APPDATA%\Virtuali\GSX\MSFS.
4. Restart MSFS 2024. To revert, close both programs, remove this INI and restore your backup.

## Limitations

These wingspan limits are estimates for flight simulation. Check nearby aircraft, buildings and vehicles before moving. GSX does not reserve neighbouring stands. The World Map may still show the original sizes. The profile leaves parking coordinates, headings, jetways and pushback routes unchanged.
