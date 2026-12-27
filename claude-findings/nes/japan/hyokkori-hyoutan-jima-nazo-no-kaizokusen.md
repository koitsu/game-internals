# Hyokkori Hyoutan-jima - Nazo no Kaizokusen (J)

Hyokkori Hyoutan-jima - Nazo no Kaizokusen (Japan).nes

- MD5: b735cf3b1ac5f34e7392ceef8bb4ce41
- SHA1: 5554ba4fa4ff10dfd3116172f6d1cf07eb73d64e
- SHA256: 78aaace92d3ffc334d19c959ea9fdd385105df82f42ebdd7469b710939e7ef07

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E0E5, RESET $FFD8, IRQ $C0C0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E73F. Buttons in `$26`, `$28`, `$05EA`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
