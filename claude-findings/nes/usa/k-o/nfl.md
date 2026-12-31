# NFL (U)

NFL (USA).nes

- MD5: 08b5cc84b7979c3edcc36b9cada93e21
- SHA1: 4b45596d4234a2828de3450955b6367fca349e84
- SHA256: a99244815c733dd1847e3245e313f80489e548ec3124c2ee6d1731b5923822f5

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C177, RESET $C001, IRQ $C000.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$00`/`$01` as read. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list at `$B2` holds states of the play, no buttons. The combinations on the field choose players and plays.
