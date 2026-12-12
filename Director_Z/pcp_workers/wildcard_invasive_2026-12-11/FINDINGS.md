# Notes wild_invasive_1
CONTROL: Z5-04 table has 8 rows (Kinematics, Probability rule, Complex structure, Composition, Dynamics, Classical limit, Records and measurement, Space/time/gravity). Matches known answer 8.
Choice (seed "invasive" -> records that are acted on): read Z6-04/Z6-05/Z6-09 (records row). Rechecked by hand Z6-09 numbers (N=6 fringe 1,7/8,11/16,1/2,23/64; 25/32; 3/4 and 5/8 reads; ACR11 count 16): all agree.
FINDING: stale status sentences. Z5-04 map line 15 says "Z6-04, working, self-checked"; Z6-04 README line 3 "self-checked only" but line 73 "Challenged once"; Z6-05 line 3 "self-checked only" vs line 130 "Challenged once". Program prog/status_scan.py -> prog/result_status.json (controls pass). Also Z6-09 line 56 "a challenger is owed" (unstruck) vs line 3; Z6-06 line 78 (chronological, later sections record challengers); Z6-08 line 324 marked superseded at line 318 (handled).
Patch: status_lines.patch (dry-run applies cleanly).
Not checked: Z6-04 programs not rerun; E7 TV=1/2 not recomputed; Z6-09 Lean is 4.19 not 4.12 (noted in file already).
