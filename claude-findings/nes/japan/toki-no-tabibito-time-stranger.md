# Toki no Tabibito - Time Stranger (J)

Toki no Tabibito - Time Stranger (Japan).nes

- MD5: f7834d69d45bfd48bbecd9fa69419d17
- SHA1: d958741a16dbaf2e91d38e4bb85575bba3ddc84a
- SHA256: 6ff36307cf7ef750154926f62f1858dd5faa0be051af9f66ed2074bec70e408e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C036, RESET $C000, IRQ $C151.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C121. Buttons in `$E2`, `$E4`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
