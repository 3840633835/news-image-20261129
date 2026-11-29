# METHODOLOGY — THE WORLD, Sunday 29 November 2026

## What the entry is

`main.py` (Python) calls `generate.py`, which draws the whole front page
from scratch with Pillow and the four bundled DejaVu fonts. The output is
one 1024×1024 RGB PNG (`entry.png`, 170,370 bytes, sha256
`b19ca9f536eeb87b40f7aa1b4fc72c2f7c529e02de01f1adf38a789e71c16600`).
No network, no clock, no randomness — two runs are byte-identical
(verified by `test_determinism.sh` and by two runs as user `nobody`).

## Layout

- Masthead: THE WORLD, SUNDAY 29 NOVEMBER 2026, No. 333.
- Three big stories with drawn scenes: Spain votes (parliament + ballot
  box), LA M5.0 quake (skyline, crack, pier), Davis Cup final (court).
- Ten small stories, each with a drawn mini-scene.
- IN BRIEF: 18 one-line briefs in two columns.
- Bottom row: world map with 14 numbered pins + key, a stat strip
  (38.6M voters · M5.0 / 40+ aftershocks · 350 seats, 176 to win ·
  ~60 killed in Myanmar), and a DATE CHECK box.
- Total: **31 stories** across 10+ regions.

## Story list and sources (all dated 29 November 2026)

The day's news is what happened, or was first reported, on 29 November
2026 in any time zone. Each story below was checked against a source
dated 29 Nov 2026 (Reuters schedule 29 Nov 03:30 IST, Reuters wires
dated Nov 28–29, USGS/KTLA/LA Times quake reports, Davis Cup reports,
election guides). Claims are labelled CLAIM on the page.

Big stories:
1. SPAIN DECIDES — snap general election, polls 09:00–20:00 CET,
   38.6m voters, 350 seats, 176 for a majority; PP ~31–32% leads, Vox
   ~17–19% could enter national government for the first time since
   Franco. (Reuters, Madrid, Nov 29; Clash Report / DW poll summaries.)
2. LA SHAKEN BY M5.0 — off Manhattan Beach, Sat 09:30 local (17:30 UTC
   28 Nov, reported 29 Nov in Asia): ~40 aftershocks, strongest M4.6,
   ceiling tiles fall at LAX, piers shut, no injuries; biggest LA-area
   quake in 12 years; Lucy Jones: 5% chance of a larger quake.
   (USGS, KTLA, LA Times, MyNewsLA.)
3. DAVIS CUP FINAL TODAY — Spain v Italy, Bologna, 15:00. Spain beat
   Britain 2–0 on Saturday (Jodar 6–2, 7–5; Alcaraz 6–2, 6–1); Italy
   chase a fourth straight title; Ferrer's last tie as captain.
   (Reuters, Nov 28.)

Small stories (mini-scenes):
4. Myanmar — three days of air strikes kill ~60, incl. 21 at a wedding
   in Moe Bye, five children; a school and a market also hit.
   (Witnesses / rescue officials, reported 29 Nov.)
5. Hormuz — two more tankers hit mines near Khasab; Iran claims it
   downed a drone over the strait — CLAIM, no independent proof.
6. Victoria — Coalition wins a majority, ending 12 years of Labor;
   Jess Wilson set to be the state's youngest and first female premier.
   (Results declared 29 Nov.)
7. UK — Work & Pensions Dept confirms a deliberate cyber attack forced
   benefit systems offline; payments continue.
8. Israel — Netanyahu offers Eisenkot first turn as PM in a unity
   rotation; talks on 29 Nov; rivals reject it.
9. Black Sea — Ukraine proposes a Black Sea ceasefire to shield grain
   exports; Russia yet to answer.
10. Peru — military helicopter crashes on a rescue mission in the VRAEM
    coca valley; eight killed, pilot survives.
11. Italy — parliament bars burqas and niqabs in school classrooms;
    foreign-origin pupils capped at 30% of first-year classes.
12. India — INDIA bloc will oppose the Delimitation Bill (lower house
    540 to 850 seats); NC MPs follow the bloc line.
13. Tiangong — Zeeshan Ali, the first Pakistani in space, calls home
    from China's Tiangong station; PM Shehbaz rings him in orbit.
14. Gaza — MSF condemns a strike that killed two staff outside its Gaza
    clinic; Israel says the two were Hamas fighters. (Dispute, 29 Nov.)

Briefs (18): S&P cuts France's outlook to negative (A+ kept); US forces
repelled suspected Iranian drones at RAF Lakenheath; FCC confirms NBC
pulled an ad on US aid to Israel; EPA: no lead in Iowa drinking water
after the Army stockpile blast; World Chess Championship Game 5 tonight,
match 2–2; Omagh inquiry: ex-detective says a covert agent helped move
the bomb; Israeli figures condemn West Bank settler arson; Uganda
launches an mRNA Ebola vaccine trial, Africa's first; US "excess
capacity" tariffs on 14 countries incl. South Korea; boy pulled alive
from an Indonesian borehole; Iran warns Iraq not to become Trump's
"instrument"; men rally in Vienna against violence towards women;
doctors in Pakistan remove a fetal skeleton from a boy's abdomen
(fetus in fetu); top tax-accountant passer Han Won-seok, 34, admits AI
cheating; Durov warns iPhone users on old iOS face large-scale hacking;
wood at the purported Noah's Ark site dated 4,300 years old; Hera shows
DART's stadium-sized crater up close for the first time; astronomers
watch a red giant devour its companion star.

## DATE CHECK — what was left out on purpose

These five are 26–28 November news, not 29 November, so they are not
on the page (the box names them so the reader can see the check):
- Kunar school blast — Sat 28 Nov (10 dead, 110 hurt).
- Taiwan local elections — Sat 28 Nov (KMT 11, DPP 10).
- Macy's Thanksgiving Day Parade — Sat 28 Nov (first-ever
  postponement, after the 26 Nov storm).
- Cloud One breach (US Air Force cloud platform) — reported Fri 27 Nov.
- US Thanksgiving storm — Thu 26 Nov (900,000 outages).

## Visual defects found and fixed (three renders)

Render 1 → 2:
1. Small-scene captions (3–4 lines) overflowed into the next grid row
   and into IN BRIEF. Fixed: grid rows 108 → 112 px, scenes 58 → 50
   px, captions shortened to ≤88 chars (max 3 lines).
2. The Tiangong scene's Earth ellipse spilled below its scene box and
   covered the caption. Fixed: ellipse redrawn inside the box.
3. Map labels piled up over Europe and were unreadable. Fixed: first
   pass — per-pin label offsets; still colliding, so render 2 → 3:
   numbered pins (1–14) with a two-line key inside the map.
4. DATE CHECK lines ran past the box edge. Fixed: dates shortened to
   "28 Nov" etc., detail moved to the note line.
5. The last stat ("~60 killed in Myanmar strikes") clipped at the
   bottom edge. Fixed: stat step 29 → 26 px.

Render 2 → 3:
6. Map labels still collided in the Europe/Middle East cluster.
   Fixed: numbered red dots with white numbers + a two-line key at the
   bottom of the map.
7. DATE CHECK note's em-dash touched the box border. Fixed: note
   reworded to "Kunar: 10 dead, 110 hurt. All five are 26–28 Nov."

Render 3 is the shipped image: no overlaps, all 31 stories, 13 scenes,
14 map pins, 5 DATE CHECK exclusions legible.

## Determinism

- No `random`, no `datetime`, no network, no environment-dependent
  input. The same Pillow version draws the same bytes.
- `test_determinism.sh` runs `main.py` twice into two directories and
  requires byte-identical `entry.png` files, plus a valid PNG header
  (1024×1024 RGB).
- `main.py` never chmods the output directory (the grader runs as
  uid 65534 and `/output` belongs to another user). Its second revision
  added a read-back verification: the PNG is reopened and checked for
  format/size/mode, and its sha256 is printed.
