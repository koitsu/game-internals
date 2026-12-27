# Dick Tracy (U)

Dick Tracy (USA).nes

- MD5: 9ff88ff18b0a4b8a51bf7776f4bcf1f4
- SHA1: 0c0a057970f671210c4d3eb99b34e52ade42f892
- SHA256: 64671926cd662e3ab8e901e67e50633a02e8c43375b0c37a8716dc6739c121dc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C7D2, RESET $C6A0, IRQ $C966.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C9CB. Buttons in `$D8`, `$D9`, `$0A`, `$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
