# Family Jockey (J)

Family Jockey (Japan).nes

- MD5: cdfc533f3e89e6c5a0df4602ca55147e
- SHA1: 049ec27ab3250bad619d0bd401ae9b8eaff23467
- SHA256: dfc15e2b835f2acfd555a7c1bb88d9f7350666dc8273b8207fe153e67215c93a

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 206, 2x16K PRG, 4x8K CHR. NMI $EC42, RESET $EB59, IRQ $EB59.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$06`/`$07` held, `$08`/`$09` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of `$08` test Start, Start or Select, A, B, or the directions. The masks in the race ($DEED, $DFB9) are for one and two players. No list of buttons was found.
