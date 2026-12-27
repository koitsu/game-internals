# Family BASIC (J)

Family BASIC (Japan) (v1.0).nes

- MD5: 0c3fc3d2971ba12a86633ddea7bfbc76
- SHA1: 7e923cc0c8316e14011f5d2e031816f48814159b
- SHA256: 117021596110014c794490ec9204b0553eee65c40b8ec1f87838f9942d629684

Family BASIC (Japan) (v2.0).nes

- MD5: 7d66309f4de33d4c9db34a61eac5f67e
- SHA1: b78716c63ddbaa785ee2d45c16e58d23d3da5300
- SHA256: 14d84486edfe673f34e81ae8523e825eeb340cefa17fa714f742c7279e6de0da

Family BASIC (Japan) (v2.1).nes

- MD5: 4aa19a05f941f42a728bd96a3b3ce15d
- SHA1: 0e3c374e7185067a1ebb4422cc12cf08c8d8c2d6
- SHA256: ee7e765495e34a10aabe24f2364dd6ff5549bd89cb46968daec9a8a342358363

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $C400, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $86DB, bank 0 $AF79. Buttons in `$0634`, `$09`, `$0A`, `$0B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: v2.0

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $C400, IRQ $FFF0.

The scan gives the same result as for the first ROM.

### Version: v2.1

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $C400, IRQ $FFF0.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Family BASIC (Japan) (v1.0).nes`.
