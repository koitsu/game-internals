# Duck Tales 2 (U)

DuckTales 2 (USA).nes

- MD5: a7f36933b432856ad073aed8673b750c
- SHA1: b27c4b68c0ee991c3debea493111b4fc6d3f1251
- SHA256: 1b6b2323ac4c974d75c07d05a625c4bec582411a04e427b0b95e8d7bc3a17c25

## Secrets

No secret button code that works was found.

Test functions of the developers (stage skip on controller 2, freezing the game, no damage) are still in the game, but no button can turn them on. They worked in the emulator only after the game's memory was changed.

## Technical details

Mapper 2 (UxROM), PRG 8x16K, CHR RAM. NMI `$C651`, RESET/IRQ `$C088`.

Status: **from code; the switched-off controls were run, with `$D8` set by hand, in MesenCE.**

Pad routine `$D329`: held `$22` (pad 1) / `$25` (pad 2), new `$21` / `$24`.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no working secret codes found

### Switched-off developer controls

Three features are still in the code, all controlled by the flag `$D8`:

| Where | What it would do if `$D8` were non-zero |
|---|---|
| `$C298`-`$C2C7` | Controller 2 A = next stage, B = previous stage (7 stages) |
| `$C059`-`$C075` | Select on controller 1 freezes and unfreezes the game |
| `$F211` | Scrooge takes no damage |

**Nothing in the ROM ever sets `$D8`.** It is cleared at Reset (`$C0BE`-`$C0DA`) and only read after that, so no button
input can turn these on. They could only be reached by changing memory (`$D8` = 1).

Seen in MesenCE with `$D8` = 1 set by hand: Select freezes the game and a second Select lets it go on. Controller 2 A goes from Niagara to the next
stage and B goes back. Touching an enemy costs no HP. With `$D8` = 0 none of this happens and the same enemy takes a hit point.

### Other checks

| Where | What |
|---|---|
| `$C35A`-`$C3C9` | Pause menu, using items |
| `$C4CA` | A/B closes messages |
| `$D4AE`, `$D4C7` | Start skips the intro and title |
| `$D69A`-`$D6EE` | Title and difficulty menus |
| `$D9D5` | Shop cursor |
| `$DC83`-`$DC97` | Stage select |

### Reset

RAM is always cleared, so there is no Reset trick.
