# Ultima - Warriors of Destiny (U)

Ultima - Warriors of Destiny (USA).nes

- MD5: 8c27c610e914af7bc3d647585687621b
- SHA1: a3d327951eb241ffe123ee8bb6862692e695f761
- SHA256: 43bc37291f55ab612cdbd3ed8917aa40913b38e7e4f6ceffe3366e968cbeb9ab

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $CE4B, RESET $C000, IRQ $FC1C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9AEA, bank 15 $CDEB. Buttons in `$01`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
