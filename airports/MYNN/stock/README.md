# MYNN · Nassau Lynden Pindling International

**Stock MSFS 2024 · GSX Pro · v1.0.0**

Gate 0 is the existing heavy position. Keep Gate 2 clear there when operating a large aircraft.

The original heavy stand has a 30 m radius. The other ten have an 18 m radius. The profile retains the simulator numbering.

| GSX stand | Class | Span | Nearest position | Center distance |
|---|---|---:|---|---:|
| Gate 1 | Gate medium | 36 m | Parking 11 | 77.3 m |
| Gate 2 | Gate medium | 36 m | Gate 3 | 47.3 m |
| Gate 3 | Gate medium | 36 m | Gate 2 | 47.3 m |
| Gate 4 | Gate medium | 36 m | Gate 3 | 61.3 m |
| Gate 5 | Gate medium | 36 m | Gate 6 | 51.6 m |
| Gate 6 | Gate medium | 36 m | Gate 7 | 41.2 m |
| Gate 7 | Gate medium | 36 m | Gate 6 | 41.2 m |
| Gate 8 | Gate medium | 36 m | Gate 9 | 48.2 m |
| Gate 9 | Gate medium | 36 m | Gate 10 | 43.9 m |
| Gate 10 | Gate medium | 36 m | Gate 9 | 43.9 m |
| Gate 0 | Gate heavy | 65 m | Gate 2 | 60.5 m |

Two matching reads of MSFS 2024 build 1.9.37.0 returned 33 parking records including service positions. This INI changes 11 aircraft positions. Distances are between reference points. They do not establish wingtip or building clearance.

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Gate 0. The editor confirmed Gate 0 (Gate heavy, 65 m), Gate 2 (Gate medium, 36 m). Watch the light pole by the right wing at Gate 0. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

[Installation and removal](README.txt) · [Profile](mynn-stock-msfs2024.ini)

## References

[Nassau parking chart](https://www.airalandalus.org/sites/default/files/MYNN.pdf#page=10) · [IFATC simulation comparison](https://www.ifatc.org/gates?code=MYNN) · [SimConnect facility fields](https://docs.flightsimulator.com/msfs2024/flighting/programming-apis/simconnect/api-reference/facilities/simconnect_addtofacilitydefinition/)
