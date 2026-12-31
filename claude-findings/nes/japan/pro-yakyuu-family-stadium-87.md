# Pro Yakyuu - Family Stadium '87 (J)

Pro Yakyuu - Family Stadium '87 (Japan).nes

- MD5: c95170bbf45b6ec20a62d9ebb4dc3dc5
- SHA1: 1ea99b5c2f56b652f5dd72c6add839c49a41ab9c
- SHA256: 9438aa510cfe93d3ca6236dde8b0a444e70939eddab992c86f67370e4583b5a6

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 206, 4x16K PRG, 4x8K CHR. NMI $F055, RESET $F000, IRQ $F000.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$09`/`$0A` held, `$0B`/`$0C` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The tests of B with a direction are throws to a base. The memory editor of the first Family Stadium (bank 3 $ECF2 there) is not in this version. At Reset the text COPYRIGHT 1987 in `$0100` decides whether the memory is cleared.
