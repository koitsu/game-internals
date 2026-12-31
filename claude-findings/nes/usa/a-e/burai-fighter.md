# Burai Fighter (U)

Burai Fighter (USA).nes

- MD5: 475d68591e6e322803ffa43052380371
- SHA1: 6b3c6cd63ef3e07b78eb6437a4ba8c2334084ba4
- SHA256: bd6842982f8b674435b954fe9669625838ce68dc7a71235154008fe5c63f37df

## Secrets

### Two special passwords

Both start at stage 1 on the easiest level, EAGLE.

| Password | What you get |
|---|---|
| **LOBB** | all three weapons at the maximum |
| **KAGA** | 100 lives (the screen shows 99) |

Confirmed: tried in the emulator.

### The hidden level ULTIMATE

Normally this fourth level appears only after you finish the game.

1. On the password screen enter **GOOD**.
2. You start at stage 1 on the level ULTIMATE.

Confirmed: tried in the emulator.

### Passwords for all stages

| Stage | EAGLE | ALBATROSS | ACE | ULTIMATE |
|---|---|---|---|---|
| 1 | - | - | - | GOOD |
| 2 | BALL | HEAD | PALM | FLAG |
| 3 | CAMP | JEEP | FALL | JOKE |
| 4 | DOLL | KING | IDEA | ONCE |
| 5 | EDEN | LIME | PLAN | PAIL |
| 6 | FACE | MILD | MONK | GOAL |
| 7 | GAME | NILE | IDOL | ICHI |

Confirmed: all 25 were tried in the emulator.

## Technical details

Mapper 4, PRG 2x16K, CHR 4x8K. NMI `$F998`, RESET `$F8D7`, IRQ `$FC90`.
Status: **from code; all 27 passwords were run in MesenCE.**

Pad routine `$FC39`: `$3D` = both controllers combined, held; `$3E` = `$74` on a fresh press.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The menu code is not in PRG: it is stored in **CHR ROM** and copied to RAM `$0300` through the
PPU (`$F6B6`). `tools/burai_ov.py` extracts it to `work/burai_ov/`.

### 1. Two special passwords

Password check: overlay 2, `$048B`. It compares four letters (A-P) with 27 words at `$0302`.
Words 25 and 26 are not stage passwords:

| Password | Effect |
|---|---|
| **LOBB** | `$C3`, `$C4`, `$C5` = `$20`: all three weapons at maximum (`$04BB`; same value a pickup gives at level 10, `$E131`) |
| **KAGA** | `$072F` = 100 lives (`$04CB`); normal is 5/4/3/3 by difficulty |

Both start at stage 1 on the easiest level, EAGLE. The level select is skipped.

Seen in MesenCE: with LOBB the status line shows A (10) for LASER, RING and MISSILE; with KAGA it shows 99 lives, because the number on
screen is one less than `$072F`.

### 2. Hidden fourth difficulty: ULTIMATE

The level select (overlay 3) offers EAGLE, ALBATROSS and ACE. The fourth, ULTIMATE, only shows
when `$0725` is set, which happens in the ending (`$F517`). Reset clears it.
**The password GOOD starts ULTIMATE at stage 1 straight away.** Seen in MesenCE: difficulty 3, 2 spare lives on screen.

### Removed: something at reset

`$F97E` reads the controllers during reset, then does `lda $3D / beq +0`: the branch goes to the
next instruction either way, so buttons held at reset do nothing.

### Other checks

| Where | What |
|---|---|
| `$F016`, `$F061` | pause. `$07FF` only makes sure Start is released between presses |
| `$EFE9` | any button ends the demo |
| `$EFD1`, `$F58D` | waits |
| `$D7A0`-`$DAEE` | gameplay |

Warm boot: `$07C0`-`$07C3` = 0,1,2,3 keeps `$07C4`-`$07CA` over Reset. No reset counter.

Seen in MesenCE (26 December 2026): the 24 stage passwords give the level (`$8B` = 0 to 3) and the stage (`$8C` = stage - 1) of the table.
