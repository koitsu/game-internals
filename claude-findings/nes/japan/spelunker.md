# Spelunker (J)

Spelunker (Japan).nes

- MD5: 78374ff795b190c80be1ed13dbe4b80a
- SHA1: 684ec0d785c66aeaacdbc4755a1d833004c4ff04
- SHA256: 06c36837f2bca4975ce8ee3e5ec04f459abd6fae29eb57fcabf5ed4a6d9fc951

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Unused test code of the developers is still in the game, but nothing starts it.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $84C6, RESET $8000, IRQ $8513.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$F2`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Leftover: the same switched-off debug mode as in the American version, bank 0 $86E6 `lda $F2; and #$00`.
