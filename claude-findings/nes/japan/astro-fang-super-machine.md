# Astro Fang - Super Machine (J)

Astro Fang - Super Machine (Japan).nes

- MD5: 1046d9fac837e3cb082eb3042884cbbb
- SHA1: a7097bcce4c3a7d4d3e845819b07e6106dd455e3
- SHA256: 377f8c0d248168256edd968eb949a5c85eb73c2acadb9b50f633cefe91570d86

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F4ED, RESET $F8F6, IRQ $F003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FA22. Buttons in `$15`, `$1E`, `$16`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
