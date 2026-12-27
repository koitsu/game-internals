# Space Shuttle Project (U)

Space Shuttle Project (USA).nes

- MD5: ecaa6a5ab16094ea97371291d03140df
- SHA1: 3de044315c1a1f8b5f659ff6f397e34f7d9fde93
- SHA256: 74355ec13359b9a39675f61ed3fb4b03af61d0f9661993fdfa69ec25ff81b261

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FFF1, IRQ $C006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CB3B. Buttons in `$79`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
