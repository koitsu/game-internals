# Igo - Kyuu Roban Taikyoku (J)

Igo - Kyuu Roban Taikyoku (Japan).nes

- MD5: 27574eec34d082bf88ab1df0c72575b4
- SHA1: 5dbacdf01a0f12635703b2d0839d9a95bac52ba7
- SHA256: b9aa749dd7ffec4a1eb8d463a76e7c75e069970b878bc1ace91b4c1b17b8c195

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 2x16K PRG, 2x8K CHR. NMI $C03F, RESET $C1CF, IRQ $C49C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $DCD3. Buttons in `$DB`, `$DC`, `$051E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
