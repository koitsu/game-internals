# Xevious (J)

Xevious (Japan) (En) (Rev 1).nes

- MD5: 93b4f2b16c689044093216182e267b3c
- SHA1: 529f0cf8a899929894af0525038b177b0b84b67d
- SHA256: a75c2d1166eedaad23c83dc52ce0216fa620737d9bc61ab61b9bed6b87d00090

Xevious (Japan) (En).nes

- MD5: 174e61f6047d48f60ceb2807777d9435
- SHA1: c4a36c14de32424f0ee2f9cd3fa8ec28103f9bf0
- SHA256: 699db8d3e397da083a15dee240b14efaf1593777fc790f23729f46ca6156538c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $FC95, RESET $FB3D, IRQ $FF64.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $FE97. Buttons in `$09`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: En

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $FCB6, RESET $FB5E, IRQ $FF61.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Xevious (Japan) (En) (Rev 1).nes`.
