# Mighty Final Fight (U)

Mighty Final Fight (USA).nes

- MD5: a8ad5d885a3e4e70ac083f4589374df8
- SHA1: d64f112d29fad63a0f4f5aca4473f60e9d1bd5a3
- SHA256: 5e70be9de1c0d272c456873216a568eb2377f5c211456c8f8330c601f3920b26

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FE00, IRQ $C13B.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: bank 7 $C284. Buttons: `$14` new, `$16` held (controller 1). Controller 2 is never looked at. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The button combinations are the normal moves of the fighters: A + B; B + Up; Down held for 16 frames, then B + Up; A + B + Left or Right.

The [Japanese version](../../japan/k-o/mighty-final-fight.md) has the same moves. Its unused test keys for controller 2 are not in this version.
