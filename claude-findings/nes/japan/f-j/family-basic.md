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

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $C400, IRQ $FFF0.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $86DB, bank 0 $AF79. Buttons in `$0634`, `$09`, `$0A`, `$0B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bit 1 of $4016, which looks like a hidden input, is the cassette recorder. The game is used with the keyboard; what can be typed was not searched for hidden commands.
