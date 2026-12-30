# Eliminator Boat Duel (U)

Eliminator Boat Duel (USA).nes

- MD5: 6721d4bcfa18c377ab92c4327c346ce5
- SHA1: 164de7b01eebf97f146298f7d0b172940a2d09ad
- SHA256: 64eb235324a3ea404eee3260f4f8bc7e8e7ba48cd3e1e0d88befc5c2cbf6edc5

## Secrets

### Choose or win races

1. On the title menu press **Start** and at once hold **B + Up**. Keep holding for about 3 seconds, until your opponent speaks.
2. On the map before a race hold **Left** and press **Select** to go to the next race (1 to 8) and its opponent. You can do this again and again.
3. Or hold **Right** and press **Select**: the race counts as won, and you get the trophy and the money.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FFBC, IRQ $C003.

Status: **from code; run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C255. Buttons in `$01`, `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 0 $8233: `$01` and $6F = $48 makes `$043A` not 0. Bank 3 $81A6 then looks for Select (`$05`) with Left (next race `$0484`) or Right (two steps of the race script, $CA42).

Seen in MesenCE (26 December 2026): with B + Up held for 200 frames after Start, `$043A` = $FF. Left + Select changed `$0484` from 1 to 2 and 3 with other opponents. Right + Select showed the picture with the trophy and $49K. Held for only 65 frames, the code was not accepted.
