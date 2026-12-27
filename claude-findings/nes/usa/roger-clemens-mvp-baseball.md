# Roger Clemens' MVP Baseball (U)

Roger Clemens' MVP Baseball (USA) (Rev 1).nes

- MD5: 0659bb611d011adaac820e0d9b717450
- SHA1: 5333475666814b040666eba34e454ae77e27ce78
- SHA256: 3f09bfb2e5cb3a927d826852806cbd9a72e973d6bf99443ea951e2d37a987b40

Roger Clemens' MVP Baseball (USA).nes

- MD5: ca573260546b04843c778c436a2b68eb
- SHA1: 536021378546727076627d5a1bd4ed38b5e42723
- SHA256: ab17267398ef8348625a5e5ed92b7537fa6d2566ae862be39ef17a62edae89ef

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $CF3F, RESET $FF9E, IRQ $CF3E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $BD0E. Buttons in `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $CF44, RESET $FFAD, IRQ $CF43.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Roger Clemens' MVP Baseball (USA) (Rev 1).nes`.
