# Superstar Pro Wrestling (J)

Superstar Pro Wrestling (Japan).nes

- MD5: ac543e46aa5447788c7aafe949fc3cd9
- SHA1: 41f1ae544164f93a0323925df68ee8242ef7f958
- SHA256: 6ab76e77c1e9fc80a28e37f3e586126c496fc841f644e8dc3a30214855ce1ea3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $D312, RESET $FFD8, IRQ $D3F6.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DDB8. Buttons in `$F5`, `$02`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
