# Family Feud (U)

Family Feud (USA).nes

- MD5: 12b865c9fb2dad0ebcba493c3261c444
- SHA1: c01258a079f3735c79a31638dc7881a3a121e3e9
- SHA256: fda81842b1ff82e271edca26654029a7d460f5b3b1ede83bdfae2abde80d521b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 2x16K PRG, 16x8K CHR. NMI $CA5E, RESET $D136, IRQ $CAC3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9B0F. Buttons in `$EA`, `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
