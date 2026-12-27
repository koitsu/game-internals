# Fleet Commander (J)

Fleet Commander (Japan).nes

- MD5: 389a46e1befd0a637907e3eb9c7d77c4
- SHA1: 743bea57020860c4f7bb162d13c3264edace6102
- SHA256: 02a25d3c49d3dd777b49faffa537d5a076a2c183b8616c74f203374be6d87d43

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $F735, RESET $8092, IRQ $F935.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8030, bank 1 $F701. Buttons in `$4C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
