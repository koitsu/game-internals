# Super Mogura Tataki!! - Pokkun Mogurar (J)

Super Mogura Tataki!! - Pokkun Mogurar (Japan).nes

- MD5: 26b7b89a02e27559b1a4643827c9d942
- SHA1: 6440aa751233aa91461c18f75af1b66fd562ca59
- SHA256: dd657680528145758c17dba9109ad91914dbc19c94cf61862f050b168ba804fe

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FC80, RESET $FF81, IRQ $FC92.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $E3D5, bank 1 $FECA. Buttons in `$00`, `$01`, `$74`, `$75`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
