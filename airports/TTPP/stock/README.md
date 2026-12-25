# TTPP · Piarco International · Stock MSFS 2024

The simulator's gates 2–15 correspond to chart stands N1–N14. Use the MSFS number in GSX. For installation and individual limits, see [README.txt](README.txt).

## v1.0.0

Changes GSX parking class and maximum wingspan at 14 gates. The 12 Medium and two Heavy assignments preserve the stock coordinates, headings and jetway logic. No paid scenery assets, GSX scripts or other profiles are included.

## Evidence and limits

The stock airport in MSFS 2024 v1.9.37.0 returned 41 parking records via SimConnect. All 14 terminal gates were Small with an 18 m radius. Matching those gate centres to the [Trinidad and Tobago CAA airport chart](https://caa.gov.tt/wp-content/uploads/2023/08/Aerodrome-Chart-TTPP.pdf) produced a unique nearest match for each gate. Differences ranged from about 4 to 21 metres.

The GSX limits approximate aircraft groups in the [north apron capacity table](https://caa.gov.tt/wp-content/uploads/2022/09/AD2.10-1-TTPP-Port-of-Spain_Piarco-Trinidad-Tobago.pdf#page=11). They include allowances for [757 and 767 winglets](https://www.boeing.com/content/dam/boeing/v2/airports/faq/wingletspans.pdf). These are simulation settings. Closely spaced stands may conflict, especially 6/7 and 11/12.

## Release checks

- Compare the extracted INI byte for byte with the profile selected for testing.
- At stock TTPP, check the GSX airport editor for Gate 6 or 12 showing Heavy and 65 m, then a Medium gate such as Gate 2 at 42 m. Record actual results separately.
- Verify that GSX selected this profile, with no competing TTPP layout. Check for any unrelated position or service changes.
- Keep screenshots and the scan report outside the release ZIP. Use the [listing draft](listing.md) when publishing to the GSX Pro Profiles category for MSFS 2024.
