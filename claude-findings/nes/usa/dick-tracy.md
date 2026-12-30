# Dick Tracy (U)

Dick Tracy (USA).nes

- MD5: 9ff88ff18b0a4b8a51bf7776f4bcf1f4
- SHA1: 0c0a057970f671210c4d3eb99b34e52ade42f892
- SHA256: 64671926cd662e3ab8e901e67e50633a02e8c43375b0c37a8716dc6739c121dc

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C7D2, RESET $C6A0, IRQ $C966.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0A` raw, one byte for each button in `$D8`-`$DF`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All button uses that were found are ordinary. The password check was not read for special words.
