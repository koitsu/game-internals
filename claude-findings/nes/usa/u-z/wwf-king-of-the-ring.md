# WWF King of the Ring (U)

WWF King of the Ring (USA).nes

- MD5: 1fdadd937e37c3e5f3a6c141b467cb77
- SHA1: 416c18e775172a76487393c8f7b0f3786596e104
- SHA256: 240c6c64bedef903ba8ebb85807f5b6bb1f06cc759b47999390a32650adb28c3

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FDD3, RESET $FDEF, IRQ $FF63.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$B1` held, `$8F` new; the directions in `$90` and `$91`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Pad routine: bank 7 $E430. Start, A, B and Select are tested one at a time.
