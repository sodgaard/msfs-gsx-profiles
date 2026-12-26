# GSX airport profiles for MSFS 2024

Each airport has its own folder, version and release ZIP. Choose the variant matching the scenery you actually use. Install one profile per ICAO.

| ICAO | Airport | Scenery | Version | Coverage |
|---|---|---|---|---|
| [TTPP](airports/TTPP/stock/) | Piarco International, Trinidad and Tobago | Stock MSFS 2024 | 1.0.0 | North terminal gates 2–15 |

## Stock profiles · v1.0.0

GSX Pro 4.1.3 loaded all seven profiles on MSFS 2024 build 1.9.37.0. We checked 18 positions in the editor and inspected the apron and service menu at one stand per airport. Each stand guide describes the sample, limitations and installation steps. The wingspan limits are estimates for simulation. Check adjacent traffic before moving.

| ICAO | Stock airport | Changed positions | Parked test | Download |
|---|---|---:|---|---|
| [CYDF](airports/CYDF/stock/) | Deer Lake | 5 | Gate 2, open ramp | [ZIP](https://github.com/sodgaard/msfs-gsx-profiles/releases/download/CYDF/stock/v1.0.0/CYDF-stock-MSFS2024-GSX-v1.0.0.zip) |
| [CYHZ](airports/CYHZ/stock/) | Halifax Stanfield | 11 | Gate 28, 65 m | [ZIP](https://github.com/sodgaard/msfs-gsx-profiles/releases/download/CYHZ/stock/v1.0.0/CYHZ-stock-MSFS2024-GSX-v1.0.0.zip) |
| [CYJT](airports/CYJT/stock/) | Stephenville | 2 | Parking 48, experimental 29 m | [ZIP](https://github.com/sodgaard/msfs-gsx-profiles/releases/download/CYJT/stock/v1.0.0/CYJT-stock-MSFS2024-GSX-v1.0.0.zip) |
| [CYQX](airports/CYQX/stock/) | Gander | 11 | Parking 24, open ramp, 65 m | [ZIP](https://github.com/sodgaard/msfs-gsx-profiles/releases/download/CYQX/stock/v1.0.0/CYQX-stock-MSFS2024-GSX-v1.0.0.zip) |
| [CYYT](airports/CYYT/stock/) | St. John's | 7 | Gate 1, 65 m | [ZIP](https://github.com/sodgaard/msfs-gsx-profiles/releases/download/CYYT/stock/v1.0.0/CYYT-stock-MSFS2024-GSX-v1.0.0.zip) |
| [CYYZ](airports/CYYZ/stock/) | Toronto Pearson | 51 | Gate 177, 65 m | [ZIP](https://github.com/sodgaard/msfs-gsx-profiles/releases/download/CYYZ/stock/v1.0.0/CYYZ-stock-MSFS2024-GSX-v1.0.0.zip) |
| [EKBI](airports/EKBI/stock/) | Billund | 20 | Gate 31, 36 m | [ZIP](https://github.com/sodgaard/msfs-gsx-profiles/releases/download/EKBI/stock/v1.0.0/EKBI-stock-MSFS2024-GSX-v1.0.0.zip) |

## Installation

Close MSFS and Couatl. Back up any existing profile for the same airport outside the GSX folder. Copy the selected INI to `%APPDATA%\Virtuali\GSX\MSFS` and restart normally. To undo, remove only that file and restore your previous profile.

## Adding an airport

1. Use `airports/<ICAO>/<scenery>/`, with uppercase ICAO and a short lowercase scenery name. Separate stock and third-party layouts. Keep each variant's profile, metadata, instructions and listing copy together.
2. Read the actual simulator parking identifiers and compare positions with available references. Record scenery requirements, unsupported stands, reproduction steps and changes. Keep raw captures and third-party packages outside this repository.
3. Run `python tools/package.py TTPP stock` for one variant or `python tools/package.py` for all. Python 3.10+ suffices. The packager checks the INI against the declared gate groups and writes only the INI and installation text to each ZIP. Extend the checks explicitly for new profile types.
4. Verify the release on matching scenery, including a representative gate from each class. Capture two original screenshots of the GSX changes, review personal details, and check the exact ZIP for zero detections on VirusTotal. Keep local evidence outside Git.
5. Tag each released variant independently, for example `TTPP/stock/v1.0.0`. Keep ZIP files out of Git. Publish the self-contained ZIP directly on Flightsim.to. Record its listing ID and update the same listing for subsequent versions. Group related variants in one airport listing where appropriate.

Only original profiles belong here. Never commit account credentials, simulator reports, private paths, third-party downloads, or active user settings.
