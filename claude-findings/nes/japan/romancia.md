# Romancia (J)

Romancia (Japan).nes

- MD5: 7dc9ec99e920a933ccc36bbfd11a9705
- SHA1: 711525660a479a86d2eb8b45ef67aaf1b18a697a
- SHA256: 703af8d54de56654533de25ec26783f28bccfe9428814894da7cb1eb7618caf8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C003, RESET $C000, IRQ $C006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C49F. Buttons in `$01`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 2 $A0AF: `ldx 01; cpy B5; cmp C4BA,y; dex`
