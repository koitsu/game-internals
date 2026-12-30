# Bikkuriman World - Gekitou Sei Senshi (J)

Bikkuriman World - Gekitou Sei Senshi (Japan).nes

- MD5: 4f1fef27bfa646b727a100993ba9361b
- SHA1: a6001d64c9070206bdb08fa0a1d5ef6c6fdd3ab7
- SHA256: abf562d0ce0b8445a57fd4f2b82c030ae790b8046babd6a600c113c25826c272

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C036, RESET $FFD0, IRQ $CD4E.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0306`-`$0309` held, `$030E`-`$0311` new, `$0312`/`$0314` combined. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses are ordinary. Leftover: A on controller 2 would let you walk through walls (bank 14 $8E92, $8B10) and B would stop the random fights ($8C27), but the pad routine ($C28C) always stores 0 instead of reading controller 2.
