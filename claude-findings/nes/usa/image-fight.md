# Image Fight (U)

Image Fight (USA).nes

- MD5: c01f0ea3a908531fef1581350483e3a1
- SHA1: e57bd7b6c91f8a80c34b7c3a2ab3a8ded9f4b9c9
- SHA256: ec027effc21d7e2ce8af748db8a2ce5d6f0cc0eb642f46c49ba44c813ec1d223

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FDE0, RESET $FF90, IRQ $FF81.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F463. Buttons in `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
