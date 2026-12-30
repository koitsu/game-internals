# Bucky O'Hare (U)

Bucky O'Hare (USA).nes

- MD5: 95d923af7d4a1a14c446dd79b6c0bb21
- SHA1: 25a6a75df507d72987a4db8f583e3c913673e727
- SHA256: 160a5be6bb94d7085386f1e41076f6085f7d26ff49e2a268a3bd9b116ce78989

## Secrets

### Play in hard mode

Every hit kills you at once.

1. On the password screen enter **HARD!**
2. The opening story plays. Then start a new game.

It lasts until Reset.

Confirmed: tried in the emulator.

### Passwords for later parts of the game

All gauges are at the maximum. With MRM2X and MRM6X everybody is rescued. With MRM2M only one friend is with you; the other three are still missing.

| Password | Where you are |
|---|---|
| **MRM2M** | the first four planets are done |
| **MRM2X** | further on |
| **MRM6X** | as far as a password can take you |

Confirmed: tried in the emulator.

## Technical details

Mapper 4, PRG 8x16K, CHR 16x8K. NMI `$FB86`, RESET `$FB3B`, IRQ `$D32C`.
Status: **from code; HARD! was run in MesenCE.**

Pad routine near `$FCF0`-`$FD2D` (controller 1 only): new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### 1. Password `HARD!` turns on a hard mode

`$BEC0` (bank 2) compares the five characters with `08 01 12 04 25` = **HARD!** (`$BFB6`) before
the normal check. (`$25` is `!`: the game's own text "THANK YOU!" uses it.) A match sets
`$3B` = 1 and goes back to the opening; no progress is loaded. Then start a new game.

`$3B` is read in one place, the player damage routine `$84FE`. Normally damage comes from a
per-enemy table (`$89D0`). With `$3B` set it is always `$80`, more than any life bar, so
**every hit kills**. It lasts until Reset.
Seen in MesenCE: HARD! sets `$3B` to 1 and the opening story plays. I did not let an enemy hit Bucky.

### 2. Normal passwords

`$BED4`-`$BF8A`. Each character becomes a 5-bit value (table `$BF8B`). Bits checked: masks
`$BFBB`, required values `$BFC0`. There is no checksum, so many words work. They set:

- `$010F`: progress. Low 4 bits = the first four planets, `$10/$30/$70` = later stages.
- `$3C`-`$40`: one byte per character. Bit 7 = rescued, the rest = one of four gauge sizes.

Built by `tools/bucky_pw.py`, a copy of the decoder:

| Password | Progress | Characters |
|---|---|---|
| MRM2M | `$0F`, first four planets done | only Bucky and the one in `$3F`, gauges at maximum. For progress $0F the code clears bit 7 of `$3D`, `$3E` and `$40` ($BF60) |
| MRM2X | `$3F` | all rescued, gauges at maximum |
| MRM6X | `$7F`, furthest the password can store | same |

The digits are right: in the graphics (1K CHR bank 10) the font runs A-Z, 0-9, then "!".

### Other checks

| Where | What |
|---|---|
| `$CD29` | title menu |
| `$CF69` | continue / password / end menu |
| `$B84F` (bank 4) | planet select |
| `$BDE4` (bank 2) | password entry |
| `$BB0C`, `$BB53`, `$BB70`, `$BB88` (bank 4), `$CDBE` | skip cutscenes |
| rest | gameplay |

Reset clears all RAM used; no button check, no warm-boot signature.

Seen in MesenCE (26 December 2026): MRM2M gives `$010F` = $0F and `$3C`-`$40` = A4 24 24 A4 24; MRM2X gives $3F and MRM6X $7F, both with A4 in all five. All three start in a different later stage. The made-up word ABCDE is not accepted. With HARD! a new game was played until an enemy touched Bucky: the damage was $80, the life `$05A0` went from $14 to 0 and he died. Without the password the same routine gave 1 damage.
