# MMUN · Cancun International

**Stock MSFS 2024 · GSX Pro · v1.0.0**

Try Gate 39 for a widebody with 38 and 40 clear. The W gates use separate IDs. Gate 33 and W2/W3 retain stock limits.

Only existing gate positions are selected. The close-packed groups of ramp positions are excluded. The comparison layout supports larger aircraft at 39. Gate 42 is too close to 41 to infer equivalent clearance.

| GSX stand | Class | Span | Nearest position | Center distance |
|---|---|---:|---|---:|
| Gate 14 | Gate medium | 36 m | Gate 15 | 48.0 m |
| Gate 15 | Gate medium | 36 m | Gate 14 | 48.0 m |
| Gate 21 | Gate medium | 36 m | Gate 22 | 48.6 m |
| Gate 22 | Gate medium | 36 m | Gate 21 | 48.6 m |
| Gate 34 | Gate medium | 36 m | Gate 35 | 44.2 m |
| Gate 35 | Gate medium | 36 m | Gate 34 | 44.2 m |
| Gate 36 | Gate medium | 36 m | Gate 35 | 45.4 m |
| Gate 41 | Gate medium | 36 m | Gate 42 | 48.7 m |
| Gate 43 | Gate medium | 36 m | Gate 42 | 56.2 m |
| Gate W 1 | Gate medium | 36 m | Gate W 2 | 41.8 m |
| Gate W 4 | Gate medium | 36 m | Gate W 3 | 41.5 m |
| Gate W 5 | Gate medium | 36 m | Gate W 6 | 44.9 m |
| Gate W 6 | Gate medium | 36 m | Gate W 7 | 42.0 m |
| Gate W 7 | Gate medium | 36 m | Gate W 6 | 42.0 m |
| Gate W 8 | Gate medium | 36 m | Gate W 9 | 42.3 m |
| Gate W 9 | Gate medium | 36 m | Gate W 10 | 42.0 m |
| Gate W 10 | Gate medium | 36 m | Gate W 9 | 42.0 m |
| Gate W 11 | Gate medium | 36 m | Gate W 12 | 49.7 m |
| Gate W 12 | Gate medium | 36 m | Gate W 11 | 49.7 m |
| Gate 16 | Gate medium | 52 m | Gate 17 | 51.5 m |
| Gate 17 | Gate medium | 52 m | Gate 16 | 51.5 m |
| Gate 18 | Gate medium | 52 m | Gate 19 | 61.2 m |
| Gate 19 | Gate medium | 52 m | Gate 20 | 58.4 m |
| Gate 20 | Gate medium | 52 m | Gate 21 | 53.3 m |
| Gate 37 | Gate medium | 52 m | Gate 36 | 49.0 m |
| Gate 38 | Gate medium | 52 m | Gate 37 | 54.0 m |
| Gate 40 | Gate medium | 52 m | Gate 39 | 58.3 m |
| Gate 39 | Gate heavy | 65 m | Gate 38 | 58.0 m |

Two matching reads of MSFS 2024 build 1.9.37.0 returned 180 parking records including service positions. This INI changes 28 aircraft positions. Distances are between reference points. They do not establish wingtip or building clearance.

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Gate 39. The editor confirmed Gate 39 (Gate heavy, 65 m), Gate 38 (Gate medium, 52 m), Gate 14 (Gate medium, 36 m), Gate W 1 (Gate medium, 36 m). Gates 38 and 40 were empty during the check at 39. Allow for the widebody wingspan before using either neighbour. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

[Installation and removal](README.txt) · [Profile](mmun-stock-msfs2024.ini)

## References

[ASUR airport data](https://www.asur.com.mx/nuestros-aeropuertos-0) · [IFATC simulation comparison](https://ifatc.org/gates?code=MMUN) · [SimConnect facility fields](https://docs.flightsimulator.com/msfs2024/flighting/programming-apis/simconnect/api-reference/facilities/simconnect_addtofacilitydefinition/)
