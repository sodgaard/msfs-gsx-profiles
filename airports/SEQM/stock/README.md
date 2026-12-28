# SEQM · Quito Mariscal Sucre International

**Stock MSFS 2024 · GSX Pro · v1.0.0**

Choose Parking 15 first or Parking 12 for a widebody. Select Parking in GSX even though these positions are gate type.

The simulator names these gate positions Parking. Both have more than 67 m to the nearest position. The tighter contact gates and remote ramp are excluded.

| GSX stand | Class | Span | Nearest position | Center distance |
|---|---|---:|---|---:|
| Parking 12 | Gate heavy | 65 m | Parking 13 | 67.8 m |
| Parking 15 | Gate heavy | 65 m | Parking 14 | 83.2 m |

Two matching reads of MSFS 2024 build 1.9.37.0 returned 49 parking records including service positions. This INI changes 2 aircraft positions. Distances are between reference points. They do not establish wingtip or building clearance.

## Simulator checks

GSX Pro 4.1.3 loaded the profile in MSFS 2024 build 1.9.37.0. We checked the service menu and apron with a Headwind A330-900neo parked at Parking 15. The editor confirmed Parking 15 (Gate heavy, 65 m), Parking 12 (Gate heavy, 65 m). At Parking 15 the right wing approached the apron edge and the jetway was on the left. Both positions use Parking IDs in the simulator. SimConnect logged a JETWAY_DATA (38) warning on return to the menu. Jetway reach was not tested. We did not run services or test simultaneous use of adjacent stands.

AI assisted with the stock parking comparison, wingspan estimates, INI generation, simulator checks and documentation. Stand IDs and coordinates came from MSFS 2024 via SimConnect.

[Installation and removal](README.txt) · [Profile](seqm-stock-msfs2024.ini)

## References

[Ecuador AIP Quito](https://www.ais.aviacioncivil.gob.ec/ifis3/aip/AD%202%20SEQM) · [IFATC simulation comparison](https://www.ifatc.org/gates?code=SEQM) · [SimConnect facility fields](https://docs.flightsimulator.com/msfs2024/flighting/programming-apis/simconnect/api-reference/facilities/simconnect_addtofacilitydefinition/)
