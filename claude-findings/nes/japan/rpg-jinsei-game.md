# RPG Jinsei Game (J)

RPG Jinsei Game (Japan).nes

- MD5: 3dea44b562c0f139cdf072d966b6c675
- SHA1: 3661fcb745d70eadfed31add868ab803dd81eddb
- SHA256: 7a44f1e658900a3530122ed69be3cc160f9982696d80664bdbec3eef8a04260c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 118, 16x16K PRG, 16x8K CHR. NMI $E04E, RESET $E473, IRQ $E1BE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E658. Buttons in `$68`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
