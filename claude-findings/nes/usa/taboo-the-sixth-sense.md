# Taboo - The Sixth Sense (U)

Taboo - The Sixth Sense (USA) (Rev 1).nes

- MD5: bff2a18af3613ff368c93d9dc695236d
- SHA1: 4c9696c90782ab0aef6083fd423a5d51c0ef2342
- SHA256: a046ffd1cd33b2ba8ea4f9521c894378a05830082e06f2a01d6753873db252f2

Taboo - The Sixth Sense (USA).nes

- MD5: 0e8087d4afb628803d8c29ec9f900c0c
- SHA1: 57f0e7be4b2d29d26af7858b7a75c58baf1a1ab7
- SHA256: 8d030236e1f325a18b550b23f2bf88085c58aaa39347d4033eae940f15122232

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $8059, RESET $8000, IRQ $FF69.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80B6. Buttons in `$0107`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $8059, RESET $8000, IRQ $FF69.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Taboo - The Sixth Sense (USA) (Rev 1).nes`.
