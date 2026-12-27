# RoboCop 2 (U)

RoboCop 2 (USA) (Rev 1).nes

- MD5: 603ad74ad9b24fcf42b48885318978b1
- SHA1: 41ca89aa7e9ca116afaea7291a5e97e289efe66c
- SHA256: ee6796fd8e729ebb9653cdc66d71fdac6e791d1d0eefaaabf91be6e496513402

RoboCop 2 (USA).nes

- MD5: ed19458f734353f21ed2d96a7e3c395c
- SHA1: 076df283cbf99c82479c9112295d96e074e78167
- SHA256: b9f4669cf7dbd97023b5bda28ac103e17830963da3745ff2847f0716b6137013

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FE51, RESET $FF64, IRQ $FE7F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DBC5. Buttons in `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.

### Version: first release

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FE4B, RESET $FF64, IRQ $FE76.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `RoboCop 2 (USA) (Rev 1).nes`.
