# Wheel of Fortune (U)

Wheel of Fortune (USA) (Rev 1).nes

- MD5: 817c30978f72db7cc7fe981e6feaf7a8
- SHA1: 64d3d6334f38c8b10e819fcfb874ca9dce13b5d3
- SHA256: 62961a3e62115b4a9d1006c442566025599d3dc944504f6164cedb6975c14256

Wheel of Fortune (USA).nes

- MD5: cd7ae36b41cdf1ae6274c4172d782374
- SHA1: 62b659203d3f08f91ec3c69634ed27f437423ab3
- SHA256: 9d861e03be1f19a16adecdc72213a135e4d3e5742fe052c1e4551908a5d0595a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FC43, RESET $FF90, IRQ $FC59.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $886F. Buttons in `$21`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.

### Version: first release

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FC3B, RESET $FF90, IRQ $FC51.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Wheel of Fortune (USA) (Rev 1).nes`.
