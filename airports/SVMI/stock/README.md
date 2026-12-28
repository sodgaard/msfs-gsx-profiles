# SVMI · Caracas Simon Bolivar International

**Stock MSFS 2024 · GSX Pro · v1.0.0**

Try Gate 12 first for a widebody. Leave its neighbours clear. The smaller 26 to 30 positions remain unchanged.

The selected large positions form a row with about 65 m or more between centres. The default radii of the smaller eastern stands are preserved.

| GSX stand | Class | Span | Nearest position | Center distance |
|---|---|---:|---|---:|
| Gate 1 | Gate medium | 36 m | Gate 9 | 60.4 m |
| Gate 2 | Gate medium | 36 m | Gate 8 | 60.6 m |
| Gate 4 | Gate medium | 36 m | Gate 9 | 58.8 m |
| Gate 8 | Gate medium | 36 m | Gate 2 | 60.6 m |
| Gate 9 | Gate medium | 36 m | Gate 4 | 58.8 m |
| Gate 25 | Gate medium | 36 m | Gate 26 | 56.8 m |
| Gate 31 | Gate medium | 36 m | Gate 32 | 44.1 m |
| Gate 32 | Gate medium | 36 m | Gate 31 | 44.1 m |
| Gate 33 | Gate medium | 36 m | Gate 32 | 46.5 m |
| Gate 6 | Gate heavy | 65 m | Gate 11 | 66.8 m |
| Gate 11 | Gate heavy | 65 m | Gate 12 | 66.4 m |
| Gate 12 | Gate heavy | 65 m | Gate 11 | 66.4 m |
| Gate 13 | Gate heavy | 65 m | Gate 14 | 66.8 m |
| Gate 14 | Gate heavy | 65 m | Gate 25 | 65.0 m |

Two matching reads of MSFS 2024 build 1.9.37.0 returned 48 parking records including service positions. This INI changes 14 aircraft positions. Distances are between reference points. They do not establish wingtip or building clearance.

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Gate 12. The editor confirmed Gate 12 (Gate heavy, 65 m), Gate 9 (Gate medium, 36 m). There was no visible contact with the terminal or adjacent jetways at Gate 12. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

[Installation and removal](README.txt) · [Profile](svmi-stock-msfs2024.ini)

## References

[Maiquetia chart](https://virtualairlines.eu/charts/SVMI.pdf#page=3) · [SimConnect facility fields](https://docs.flightsimulator.com/msfs2024/flighting/programming-apis/simconnect/api-reference/facilities/simconnect_addtofacilitydefinition/)
