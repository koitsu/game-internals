# Fantasy Zone II - Opa-Opa no Namida (J)

Fantasy Zone II - Opa-Opa no Namida (Japan).nes

- MD5: 8e20966cdc1d856b0b144c213e22473b
- SHA1: efe943c7835b65daa7a068c0c06f8f2a3cfdbf73
- SHA256: 24c1c9316d28d9f895b9fb97caeeb3a1925ebcc835e2bab3fd7b80830c1d1322

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 67, 8x16K PRG, 16x8K CHR. NMI $C8BA, RESET $C096, IRQ $C95B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 6 $84E7. Buttons in `$065E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
