# Verifiable presentation draw

15 teams (T1–T15); 3 sessions, 5 teams each. Presentation order is also randomized.

## Fixed parameters
- Draw: 2026-11-28 17:00:00 UTC (17:00 GMT, specified by instructor).
- drand Quicknet round: 34360612 (genesis 1692803367, 3-second period; round 1 starts at genesis).
- Sessions: December 10, 17, and 24, 2026.
- Algorithm: hash UTF-8 `lowercase_hex_randomness:team_id` using SHA-256, rank by full hexadecimal hash then ASCII team ID, divide into blocks of 5.
- Exact rules and their SHA-256 fingerprint are included in the package.

## Student guide
Open `how-it-works.html` from the navigation bar for the visual explanation, practice ranking tool, and independent verification instructions. The practice tool is separate from the official draw.

## Reproduce
After the draw obtain the verified 64-character randomness from a signature-verifying drand client (see https://docs.drand.love/developer/). Run `python3 verify.py <randomness>`. The Python script reproduces the ranking and prints each hash; it does **not** independently verify the BLS signature. Compare the rules fingerprint, session assignments and hashes with the app. You can download CSV and JSON evidence from the page after verification.