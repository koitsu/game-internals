# Ski or Die (U)

Ski or Die (USA).nes

- MD5: eba43efe25e7807ae68f969dfb9608e5
- SHA1: cc55c516852e03e2c3fcbc938dfaa094172abf04
- SHA256: 37056575765065978ff36ebca758507e7a286400d41fb1c00ac8fed4925378e5

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E43B, RESET $FFEA, IRQ $E48E.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: bank 7 $E54B. Buttons: `$00`/`$01` as read, `$38` new and `$3A` held (controller 1), `$39`/`$3B` the same for controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of `$38`-`$3B` that were found test single buttons or A or B. The lists that the filter found compare positions on the slope (`$68`/`$69`), and `$1B` is a frame counter.

The word SECRET is in a hint of the shop owner: there is a secret path in the downhill trail. It belongs to the map of that event and needs no button code. Where the path is was not found out.
