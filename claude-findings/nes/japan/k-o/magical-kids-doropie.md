# Magical Kid's Doropie (J)

Magical Kid's Doropie (Japan).nes

- MD5: e0975b14fd1ab4d1414b698b366fdd86
- SHA1: 0b04eeb57e5a9992ce233900af9698aad12a5cb5
- SHA256: e7c05d78684879d2c7802ddff736b1534c9b9dfe9ab9aaa8ed4b752eaa6fff37

## Secrets

All codes work on the title screen, when the word **START** is there. You enter them on **controller 2**. Then you hold **Select** on controller 1 and start the game with **A** or with **Start**; that decides what you get. Keep Select held until the screen changes.

There are two codes. The first button that you press must already be right; after a mistake use Reset.

- Code 1: **Up, Down, Up, Down, Left, Right**
- Code 2: **Up, Up, Down, Down, Left, Right, Left, Right, A, B, A, B**

### Stage select

Code 1, then **Select + A**. A yellow screen with the number 00 opens.

- **Left / Right** chooses the first or second digit, **Down / Up** changes it. The first digit is the round (0-4), the second the part of it (0-3).
- **A** starts there. **Select** starts there too and also makes you invincible. **B** goes back to 00.

Confirmed: tried in the emulator.

### Invincible

Code 1, then **Select + Start**. Enemies cannot hurt you.

Confirmed: tried in the emulator. Without the code Doropie lost energy at the same place.

### Two other looks for Doropie

- Code 2, then **Select + A**: a red-haired woman without a hat.
- Code 2, then **Select + Start**: Doropie with a red hood instead of the witch's hat.

Confirmed: tried in the emulator.

The American version, [The Krion Conquest](../../usa/k-o/krion-conquest-the.md), does not have these codes.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E11B, RESET $E100, IRQ $E180.

Status: **read in the code; tried in MesenCE.**

Buttons: `$16` / `$17` held (controller 1 / 2), `$59` buttons, `$58` directions. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- On the title screen bank 1 $BF15 ($9F15 when it runs) writes each new press of controller 2 (`$17`) into the 12 bytes at `$C4`; `$BE` is the place.
- When the title ends with Select held, $BF39 looks at the buttons `$59`: 05 (Select + A) or 0C (Select + Start). $BF70 compares `$C4`-`$C9` with 10 20 10 20 40 80, $BF83 all twelve with 10 10 20 20 40 80 40 80 01 02 01 02.
- 05 and code 1: `$31` + 1, so $E2B3 calls the stage select ($E4CA; bank 4 $9690). It sets `$41` and `$42`. Select there sets `$4E` = 1 ($96E9).
- 0C and code 1: `$4E` = 1. $DBC2 then clears the damage `$47`.
- Code 2: `$FF` = 1 or 2. $E79A then takes other pictures for the player ($68/$69 or $4A/$4B, not $40/$41).

### Seen in MesenCE

Stage select with 2-1 and 4-0 started there. After the same walk the energy `$4C` was $14 with the code and $10 without it.
