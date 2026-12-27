# Ballblazer (J)

Ballblazer (Japan).nes

- MD5: 2ff8c8ec53ac7f821d62bbfaed4705dd
- SHA1: e40e81626e7ae8638d44e4367188df7859861e36
- SHA256: 9a5bb89d6810840caf57b16df1b37f0e8825e15c4dcfdde35428a8c16f523dde

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $0109, RESET $C9F0, IRQ $F256.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 6 $9AC9, bank 7 $E1DD. Buttons in `$0400`, `$0401`, `$0580`, `$0433`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
