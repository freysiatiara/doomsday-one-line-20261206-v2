# STATUS — Doomsday v2

## Standing entry (v1)
- Submission `01a23c5b-41a1-7211-b648-76d87b62981a`, R1 #705/2542, R2 #1268/3024,
  R3 #1257/3459, score 0.563526.
- Text (86 chars): "March 14, 2027: on Pi Day, the universe runs out of digits and rounds us down to zero."
- Paid line: #1 winner-take-all, $2. v1 is far outside the paid zone (rule 3 does not freeze it).
- v1's strength: a perfect day↔reason fit (Pi Day ↔ digits/rounding). Its weakness:
  the joke is a single pun with no escalation and no laugh-out-loud image.

## Local scores (judge brief criteria, 1–5 each)
Criteria: (1) date + funny reason in one line, (2) joke lands / surprises,
(3) day↔reason fit as one idea, (4) invention / fresh scenario,
(5) tight and readable, no long wind-up.

| Cand | C1 | C2 | C3 | C4 | C5 | Total |
|------|----|----|----|----|----|-------|
| D13 WINNER | 5 | 5 | 5 | 5 | 5 | 25 |
| D01 | 5 | 3 | 4 | 3 | 5 | 20 |
| D02 | 5 | 3 | 4 | 3 | 5 | 20 |
| D03 | 5 | 3 | 4 | 3 | 4 | 19 |
| D04 | 5 | 4 | 5 | 4 | 5 | 23 |
| D05 | 5 | 4 | 3 | 4 | 4 | 20 |
| D06 | 5 | 3 | 4 | 3 | 4 | 19 |
| D07 | 5 | 5 | 4 | 4 | 4 | 22 |
| D08 | 5 | 4 | 4 | 4 | 4 | 21 |
| D09 | 5 | 4 | 4 | 4 | 5 | 22 |
| D10 | 5 | 3 | 4 | 4 | 5 | 21 |
| D11 | 5 | 4 | 4 | 4 | 5 | 22 |
| D12 | 5 | 4 | 5 | 3 | 4 | 21 |
| D14 | 5 | 3 | 4 | 4 | 4 | 20 |
| D15 | 5 | 4 | 3 | 4 | 4 | 20 |
| v1 | 5 | 4 | 5 | 4 | 5 | 23 |

## Pairwise (head-to-head, judge criteria in order)
- D13 vs v1: D13 wins 2–0 (3 ties). C1 ties (both give a date + reason).
  C2: D13's escalation — audit the planet, then repossess the sun — is a bigger,
  more surprising laugh than v1's single digits pun. C3 ties (Tax Day ↔ IRS is
  as definitional as Pi Day ↔ digits). C4: repossessing the sun is a fresher,
  more unlikely scenario than running out of digits. C5 ties (98 vs 86 chars,
  both tight). Margin is narrow (1–2), but D13 is the better ticket.
- D13 vs D07 (Black Friday trampling): D13 wins on C2/C4 — the trampling image
  is a familiar Black Friday cliché; the IRS repossessing the sun is the bigger
  surprise and the more inventive escalation.
- D13 vs D11 (fireworks unionize): D13 wins on C2 — the sun repossession lands
  harder than the union gag, and D13 is tighter (98 vs 115 chars).
- D13 vs D04 (sun clocks out): D13 wins on C2 — "clocks out early" is gentle;
  "repossesses the sun" escalates.
- D13 vs D05 (Halloween housing market): D13 wins on C3 — D05's housing-market
  reason is really about housing, not Halloween; D13's day and reason are one idea.
- Avoided saturated families: free-trial/warranty, Valentine's-dump, NYE ball-drop.

## Why D13
Date and reason are one idea (Tax Day ↔ IRS), the joke escalates twice (audit the
planet → repossess the sun), the scenario is fresh, and it lands in 98 tight
characters with no wind-up.

## Verification
- `python3 -P -s main.py` from a foreign cwd, run twice: byte-identical
  `/output/entry.txt`, 98 chars, UTF-8, within the 1–200 gate.
- Preflight: exit 0 (see coordinator report).
