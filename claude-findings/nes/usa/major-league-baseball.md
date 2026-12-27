# Major League Baseball (U)

Major League Baseball (USA) (Rev 1).nes

- MD5: 8ff00b9f6e1b0d4501804313fa7a6365
- SHA1: b7f6b2fc33d6d97ce0faa6fdf3eeabff33c5cd8a
- SHA256: fabc7b9e293d1a6572259f17f4dae533fbbd103daca12d11ec7e106e76fd5fc7

Major League Baseball (USA).nes

- MD5: 33d9e0ed69967591dff54ba95363f98b
- SHA1: bbd64bc72603aea0c7656ec1772c0caf6cf0b586
- SHA256: e2430911b3a18a4b0a4cc846709b90f8213e5689e7c66e02c970368deda5d9d2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $84A0, RESET $8000, IRQ $851E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80D1. Buttons in `$0305`, `$0116`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $849B, RESET $8000, IRQ $8519.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Major League Baseball (USA) (Rev 1).nes`.
