# DuckTales 2 (J)

DuckTales 2 (Japan).nes

- MD5: 61a3abb2c86a475261a646b7391ed129
- SHA1: c322566929904ff1fbafdd19b64dae0a28c8297e
- SHA256: 8ab01dd9987f55793bd6e00edf757be4a54b7acf84755ccc7538ec22293db62c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C651, RESET $C088, IRQ $C088.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D319. Buttons in `$21`, `$22`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
