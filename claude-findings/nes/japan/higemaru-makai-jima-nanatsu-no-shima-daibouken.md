# Higemaru - Makai-jima - Nanatsu no Shima Daibouken (J)

Higemaru - Makai-jima - Nanatsu no Shima Daibouken (Japan).nes

- MD5: a1233b8a1fdb8be3a3a8a8617fe720f8
- SHA1: 0b48dbdfd8fc93de71f3abf2664ad675ddf51762
- SHA256: c52aa475af9a6370dd7652e6d0df82d7904bef5ffa09d010e83cdeb2b445e8c1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0CF, RESET $C081, IRQ $C11F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C397. Buttons in `$7E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
