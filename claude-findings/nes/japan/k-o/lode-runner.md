# Lode Runner (J)

Lode Runner (Japan).nes

- MD5: c57b8ba0e30d628bec7b2f1c7483cd6d
- SHA1: 7b47ccd9910088b1f8ee3f67a683c2a2827f0bfc
- SHA256: d096bf4446b55245749a5ad5749990b74e20787bc0ba83ff23a374177a76de0c

## Secrets

### Game speed

1. In the game press **Select** to go to the screen STAGE.
2. Hold **Select** and press **A** to make the game faster, or **B** to make it slower. Each press is one step. A sound tells you that it worked, but no number is shown.
3. Without Select, **A** and **B** choose the stage.

The speed stays until you press Reset. Do not go too far: after the fastest speed comes a very slow one.

Not tried yet: this comes from reading the game's code. It works in the American version, which has the same code.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C02C, RESET $C000, IRQ $FFF9.

Status: **from code.** Nothing was run.

Buttons: `$06` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$C4EA lowers and $C50B raises `$E5`, the number that the game waits for ($C49F). It is $23 at the start.

Also: in EDIT MODE, Select looks for the Famicom keyboard ($E9B8) and opens a menu with SAVE and LOAD if it is there. Select + Start leaves the editor ($E70E).
