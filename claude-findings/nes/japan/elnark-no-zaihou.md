# Elnark no Zaihou (J)

Elnark no Zaihou (Japan).nes

- MD5: ed43776d5f27a494fb97578bf6507f23
- SHA1: 77fd57398b1e5e91b65ebe0f9a24f7be28482599
- SHA256: 28e0962d76268f4d5f3ca24680381e9cb2285f95af5be00364cb93f95fde02a5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0DF, RESET $C008, IRQ $FAF5.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C214. Buttons in `$16`, `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
