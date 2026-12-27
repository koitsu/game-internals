# City Connection (J)

City Connection (Japan).nes

- MD5: ac4824fa7d6546261cd006d57f4d9bf3
- SHA1: ea2e8d9a61f2239739b4d0686a5d26607c4f8b49
- SHA256: 940f588e324c3739117ea17e7c27620b44727762e07fa852f797387f00bfc1ce

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 87, 1x16K PRG, 2x8K CHR. NMI $869E, RESET $8000, IRQ $873F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C43F. Buttons in `$19`, `$1D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
