# EKBI Billund – GSX Profile for Stock MSFS 2024

**v1.0.0 · MSFS 2024 · GSX Pro Profiles**

## AI disclosure

AI assisted with the stock parking comparison, simulation limits, INI generation, validation and documentation. Stand IDs and positions came from MSFS 2024 via SimConnect.

## Description

This GSX Pro profile adjusts the parking type and maximum wingspan at 20 positions at the stock Billund airport (EKBI). It preserves the MSFS parking numbers, locations and headings.

The north terminal gates and two remote rows use a 36 m narrowbody limit. Use Gate 31 for a first check. The real widebody centerlines 27, 36 and 39 have no separate stock gate IDs. No nearby gate has been relabeled for an A330. The south apron is unchanged.

- Gate medium, 36 m — Gate 26, Gate 28, Gate 29, Gate 31, Gate 32, Gate 34, Gate 35, Gate 37, Gate 38, Gate 40
- Ramp large, 36 m — Parking 65, Parking 66, Parking 67, Parking 68, Parking 69, Parking 90, Parking 91, Parking 92, Parking 93, Parking 94

## Simulator checks

GSX Pro 4.1.3 loaded this profile in MSFS 2024 build 1.9.37.0. The editor confirmed Gate 31 (Gate Medium, 36 m) and Parking 65 (Ramp GA Large, 36 m). We checked the apron and service menu with a parked Citation CJ4 at Gate 31. Gate 31 has a jetway and Parking 65 is a remote stand. Neither is sized for an A330. We did not run services, test docking or measure clearance with adjacent traffic.

## Requirements

GSX Pro and the stock MSFS 2024 EKBI layout. Do not combine with replacement airport scenery or another EKBI profile. No online handler is required.

## Installation

1. Close MSFS and Couatl.
2. Move any existing EKBI profile and companion files outside the GSX folder as a backup.
3. Extract the ZIP and copy only ekbi-stock-msfs2024.ini to `%APPDATA%\Virtuali\GSX\MSFS`.
4. Restart MSFS 2024 and select a EKBI position in GSX. To revert, close both programs, remove this INI and restore your backup.

## Limitations

The alternate widebody centerlines at the real airport do not have corresponding stock parking IDs.
The limits are simulation estimates. Check wingtip, terminal and vehicle clearance with the aircraft you fly. GSX does not reserve adjacent stands. The World Map may still display the original size. No jetways, pushback routes or ground vehicles are added. For flight simulation only.
