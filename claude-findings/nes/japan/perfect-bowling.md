# Perfect Bowling (J)

Perfect Bowling (Japan).nes

- MD5: 7cb786c0e88b4895483fb69fda780af5
- SHA1: 663333337b5a7da57a26e274a40b8f51dbe06ca8
- SHA256: e0f4bcaa0756da220ef752b5b17b74e4ef257be18e4d325b3f6f6c3a13244abe

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $F2C2, RESET $F281, IRQ $F312.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E9DD. Buttons in `$06`, `$00`, `$14`, `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
