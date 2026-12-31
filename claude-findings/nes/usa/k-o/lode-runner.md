# Lode Runner (U)

Lode Runner (USA).nes

- MD5: 392242ff845659690d875c685d6fb77c
- SHA1: 0c7d5688df5dd94c70622d5fc8849e435d103d9e
- SHA256: 011e0176ba23a6ff7e8e4d85e07982b488f5f9c690a27ef6e45c6519d0fa42fb

## Secrets

### Game speed

1. In the game press **Select** to go to the screen STAGE.
2. Hold **Select** and press **A** to make the game faster, or **B** to make it slower. Each press is one step. A sound tells you that it worked, but no number is shown.
3. Without Select, **A** and **B** choose the stage.

The speed stays until you press Reset. Do not go too far: after the fastest speed comes a very slow one.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C02C, RESET $C000, IRQ $FFF9.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$06` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$C4EA lowers and $C50B raises `$E5`, the number that the game waits for ($C49F). It is $23 at the start.

Also: in EDIT MODE, Select looks for the Famicom keyboard ($E9B8) and opens a menu with SAVE and LOAD if it is there. Select + Start leaves the editor ($E70E). The American version still has all this.

Seen in MesenCE: `$E5` went from $23 to $20 with three presses of A, and to $21 with one of B.
