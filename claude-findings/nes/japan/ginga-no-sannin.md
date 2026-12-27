# Ginga no Sannin (J)

Ginga no Sannin (Japan).nes

- MD5: e2486d2f635d473d50e60079b27adac0
- SHA1: c2ffe139e9be5cda99c16a56df56e74c6ec67795
- SHA256: 8ab41331f89612819f65099ad9a971ce967b8b78e0d822aa1bfd934ca737ac38

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $EF23, RESET $ED48, IRQ $EF9B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $BFD7. Buttons in `$12`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
