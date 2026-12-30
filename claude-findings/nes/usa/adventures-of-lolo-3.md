# Adventures of Lolo 3 (U)

Adventures of Lolo 3 (USA).nes

- MD5: d3236f83d6dac924309dee402a30e04a
- SHA1: 9ad704ae78f0d6c21f2664e8bc1cd30cdf16ec94
- SHA256: 8fd4594e2fead48def2b5993a7817121416087a97f819d38b0ffd26c38fc2a0a

## Secrets

All secrets are passwords for the password screen. They have 16 characters. The spaces below are only there to make them easier to read; do not type them. **\*** stands for the heart and **+** for the cross on the keyboard of the password screen.

### Small scenes with the characters

A character moves around the password window for a few seconds. Then you can enter a password again.

| Password | What you see |
|---|---|
| `LOLO LOOK PLEA SE**` | blue Lolo |
| `LALA LOOK PLEA SE**` | pink Lala |
| `*SNA KEY+ MONS TER*` | a green snake |
| `*LEA PER+ MONS TER*` | a green creature |
| `*SKA LWG+ MONS TER*` | a small white creature, quickly |
| `*ROC KY++ MONS TER*` | a grey block |
| `*MED USA+ MONS TER*` | a white round creature |
| `*GOL +GOL MONS TER*` | a round outline that turns into a pink creature |
| `*ALM ARK+ MONS TER*` | a dark grey round creature |
| `DONM EDUS AMON STER` | a pink horned creature |
| `*CAP OXX+ MONS TER*` | a pale face, then a dark shape and the face again |

Confirmed: tried in the emulator.

### Sound test

- **Music:** enter the number (00 to 23), then `00 LOLO 3BGM TEST`. For example `0500 LOLO 3BGM TEST` plays music number 5.
- **Sound effects:** enter the number (00 to 48), then `00 LOLO 3FGM TEST`. For example `4800 LOLO 3FGM TEST` plays effect number 48.

Confirmed for four of these passwords in the emulator: the game starts the right sound. Nobody has listened to them yet.

None of these passwords gives you lives or another level.

## Technical details

Mapper 1 (MMC1), PRG 8x16K, CHR 16x8K. Fixed bank 7. NMI $D677, RESET $FFF0 -> $E207.

Status: **from code; the 11 character scenes and four of the sound test passwords were run in MesenCE.**

Pad routine $D62F: held `$08` / `$09`, new `$0A` / `$0B` (pad 1 / pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
No code was found that uses pad 2.

### Secret: 84 special passwords

When a password is submitted ($932B, bank 1), $93E2 compares the 16 characters in `$0600` with a
list of fixed words (pointers at $9410, text from $94BA). Only if none match is it checked as a
normal password ($9A0A). The result selects a script from the table at $812A.

The password keyboard (table $9290) has 0-9, A-Z and four symbols. Shapes read from CHR 4K bank $1F:
$D7 cross, $D6 heart, $D5 diamond, $D4 triangle. Below, `*` = heart, `+` = cross.
Words are split into groups of four for readability; there is no space to type.

#### Character scenes (11)

Each starts object `$1B` with a number, which selects a scene script from the table at $8005.
Afterwards the script goes back to password entry ($81F1). The scenes are scripted sprite movement.
Seen in MesenCE: after END, a small character moves around the password window for a few seconds, then leaves.

| Password | Scene script | What is seen |
|---|---|---|
| `LOLO LOOK PLEA SE**` | $866D | blue Lolo goes down the left side, then right along the bottom |
| `LALA LOOK PLEA SE**` | $86BA | pink Lala does the same mirrored: down the right side, then left |
| `*SNA KEY+ MONS TER*` | $8707 | a green snake crosses the window: left along the top, down, then right |
| `*LEA PER+ MONS TER*` | $87A3 | a green creature goes right along the top |
| `*SKA LWG+ MONS TER*` | $8861 | a small white creature goes up the right side, quickly |
| `*ROC KY++ MONS TER*` | $88BB | a grey block goes right along the top |
| `*MED USA+ MONS TER*` | $8960 | a white round creature goes down the left side |
| `*GOL +GOL MONS TER*` | $8A71 | a round outline appears below the window, turns into a pink creature, and that goes left |
| `*ALM ARK+ MONS TER*` | $8B0E | a dark grey round creature goes right along the bottom |
| `DONM EDUS AMON STER` | $8BF1 | a pink horned creature goes down the left side |
| `*CAP OXX+ MONS TER*` | $8CEC | a pale face at the top left, then a dark shape and the face again further down |

#### Sound test (73)

| Password | Effect |
|---|---|
| `nn00 LOLO 3BGM TEST`, nn = 00-23 | stops the music, waits, plays music number nn |
| `nn00 LOLO 3FGM TEST`, nn = 00-48 | stops sound effects, waits, plays effect number nn |

Seen in MesenCE: `0000` and `2300` with BGM and `0000` and `4800` with FGM call the sound routine with exactly that number, and the
password screen stays open. I checked the calls, not the sound itself.

nn is decimal. Examples: `0000 LOLO 3BGM TEST`, `2300 LOLO 3BGM TEST`, `4800 LOLO 3FGM TEST`.
Scripts: BGM $827F-$83B6 (call $D6E6), FGM $83B7-$8633 (call $D703).

None of the 84 scripts was seen to change progress, lives or the starting level.

### Normal passwords

32-symbol alphabet at $93C2: `23456789BCDFGHJKLMNPQRSTVWYZ` plus the four symbols. It has no
0, 1, A, E, I, O, U or X, so a special word can never be a normal password. The data is scrambled
and has a checksum ($9BBE, $9BE0).

### Other input checks

- In a room (bank 5): Start $84D9 ends the current room loop. Select $84FA does one thing in areas
  0 and 1 (sets `$015D` bit $04) and another elsewhere (raises `$65`), which looks like giving up.
  Both act on a single held button, not a sequence.
- Map (bank 6): A or B with no direction, $96CD, flips `$52` bit $01, apparently swapping Lolo/Lala.
- Generic helpers used by scripts: direction $C3AE, A/B $C43E, Start $C464, Select $C476, any $C488.
- No button sequence or multi-button combination was found.

### Reset

$E207 -> $E22F -> $C000 restarts the game. No signature or press counter was found.
