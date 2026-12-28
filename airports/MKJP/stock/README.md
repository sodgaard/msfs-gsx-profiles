# MKJP · Kingston Norman Manley International

**Stock MSFS 2024 · GSX Pro · v1.0.0**

Try Gate 16 with 15 and 17 clear. Verify the jetway and the adjacent service road before docking.

Stock IDs run from 14 to 22. The real-world gate numbering cannot be copied directly. Gate 16 has about 60 m to the nearest neighbour, so the 65 m option assumes adjacent vacancies.

| GSX stand | Class | Span | Nearest position | Center distance |
|---|---|---:|---|---:|
| Gate 14 | Gate medium | 52 m | Gate 15 | 52.2 m |
| Gate 15 | Gate medium | 52 m | Gate 14 | 52.2 m |
| Gate 22 | Gate medium | 52 m | Gate 21 | 57.5 m |
| Gate 16 | Gate heavy | 65 m | Gate 17 | 59.7 m |

Two matching reads of MSFS 2024 build 1.9.37.0 returned 32 parking records including service positions. This INI changes 4 aircraft positions. Distances are between reference points. They do not establish wingtip or building clearance.

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Gate 16. The editor confirmed Gate 16 (Gate heavy, 65 m), Gate 15 (Gate medium, 52 m). The wings appeared clear at Gate 16 with the adjacent positions free. The 65 m limit exceeds the distance to the nearest stand centre. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

[Installation and removal](README.txt) · [Profile](mkjp-stock-msfs2024.ini)

## References

[Kingston parking chart](https://www.resource2100.com/admin/resources/MKJP.pdf#page=17) · [IFATC simulation comparison](https://ifatc.org/gates?code=MKJP) · [SimConnect facility fields](https://docs.flightsimulator.com/msfs2024/flighting/programming-apis/simconnect/api-reference/facilities/simconnect_addtofacilitydefinition/)
