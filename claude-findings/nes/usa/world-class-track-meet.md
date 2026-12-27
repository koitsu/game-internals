# World Class Track Meet (U)

World Class Track Meet (USA) (Rev 1).nes

- MD5: 66d3bb79e1bb42c37adbe63a0bbbf034
- SHA1: 514621ba58d6f9f1c4c340a075c02058fca7c481
- SHA256: f05a1f2cc53d01d7386121f6f82c6c5d1ca3752355a3ff818ad5f5a044dc958f

World Class Track Meet (USA).nes

- MD5: 595d68453a4b4bc0375d0dfb744b4aa4
- SHA1: b1511a19a36bc1931f8fe83755eda33f4ca76105
- SHA256: cb473dd9946d7c348b2e161a2f683f75ff84d8f7f5e2b7e3243e1e57088c9c22

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $F803, RESET $F6FD, IRQ $C0C0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $CF9A. Buttons in `$0189`, `$0188`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $F7F6, RESET $F6F0, IRQ $C0C0.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `World Class Track Meet (USA) (Rev 1).nes`.
