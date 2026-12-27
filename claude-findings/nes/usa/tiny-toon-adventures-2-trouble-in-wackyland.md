# Tiny Toon Adventures 2 - Trouble in Wackyland (U)

Tiny Toon Adventures 2 - Trouble in Wackyland (USA).nes

- MD5: 8ae3b6302d42d3d501a001da2aef56b0
- SHA1: 9ea2ddf0ff398551a9f9578e2e1f12524e333815
- SHA256: a9ec70c83d22f35a058f4dc443111db74d33560c1ccf170efa6bd3d8986ae635

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FE47, RESET $FDD3, IRQ $F9E4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FF90. Buttons in `$04A0`, `$0470`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
