# Shin Satomi Hakken-Den - Hikari to Yami no Tatakai (J)

Shin Satomi Hakken-Den - Hikari to Yami no Tatakai (Japan).nes

- MD5: d86872ed047e1cb8ba83364202379f9d
- SHA1: ac0d556b93a6274b64f6f3beb3225100c8476129
- SHA256: 072b60f3f6d93c9f961094328d900ee015daffed74bc2470ad78caed9555ead4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FF5C, IRQ $FF5C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C1FE. Buttons in `$36`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 15 $C027: "KAZZOH"
