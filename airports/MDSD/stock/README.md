# MDSD · Santo Domingo Las Americas International

**Stock MSFS 2024 · GSX Pro · v1.0.0**

Try P11 or P14 for a widebody. Leave adjacent positions vacant. L4 and L7 remain ramps.

The P gates have about 65 to 68 m centre spacing. The L group is more tightly spaced. The C and R apron groups remain untouched.

| GSX stand | Class | Span | Nearest position | Center distance |
|---|---|---:|---|---:|
| Gate L 1 | Gate medium | 36 m | Gate L 2 | 50.8 m |
| Gate L 2 | Gate medium | 36 m | Gate L 1 | 50.8 m |
| Gate L 3 | Gate medium | 36 m | Gate L 4 | 56.8 m |
| Gate L 5 | Gate medium | 36 m | Gate L 4 | 43.8 m |
| Gate L 6 | Gate medium | 36 m | Gate L 5 | 56.0 m |
| Gate P 11 | Gate heavy | 65 m | Gate P 14 | 68.0 m |
| Gate P 14 | Gate heavy | 65 m | Gate P 11 | 68.0 m |
| Gate P 16 | Gate heavy | 65 m | Gate P 18 | 65.4 m |
| Gate P 18 | Gate heavy | 65 m | Gate P 16 | 65.4 m |

Two matching reads of MSFS 2024 build 1.9.37.0 returned 41 parking records including service positions. This INI changes 9 aircraft positions. Distances are between reference points. They do not establish wingtip or building clearance.

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Gate P 11. The editor confirmed Gate P 11 (Gate heavy, 65 m), Gate L 1 (Gate medium, 36 m). At P 11 the nose was close to the parked jetway and the wingtips extended beyond the painted lines. Check adjacent traffic. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

[Installation and removal](README.txt) · [Profile](mdsd-stock-msfs2024.ini)

## References

[Dominican AIP](https://aip.sna.gob.do/Map/Mdsd) · [SimConnect facility fields](https://docs.flightsimulator.com/msfs2024/flighting/programming-apis/simconnect/api-reference/facilities/simconnect_addtofacilitydefinition/)
