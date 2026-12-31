# Venus Senki - Back the City (J)

Venus Senki - Back the City (Japan).nes

- MD5: 1eb4b0e8e51a51f5714d87823952580f
- SHA1: 30d2ab4aaad05c2202b1ad89abf93f4871b3fe21
- SHA256: 944c325a2f70d5b680ffa2f4d4873c9cbda900396287c220fc37ad3ca197f4d8

## Secrets

### Stage select

Choose CONTINUE and type one of these passwords, then おわる:

| Stage | Password | Stage | Password | Stage | Password |
|---|---|---|---|---|---|
| 1 | はるぼういち | 6 | はるぼうろく | 11 | はるぼういちいち |
| 2 | はるぼうに | 7 | はるぼうなな | 12 | はるぼういちに |
| 3 | はるぼうさ | 8 | はるぼうはち | 13 | はるぼういちさ |
| 4 | はるぼうし | 9 | はるぼうく | 14 | はるぼういちし |
| 5 | はるぼうご | 10 | はるぼういちまる | 15 | はるぼういちご |

It is always はるぼう and then the number of the stage, read digit by digit.

Confirmed: tried in the emulator. はるぼうさ and はるぼうく were typed; the game went to stage 3 and stage 9.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C36F, RESET $FFD8, IRQ $C0C0.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $C6F7. Buttons in `$3B`, `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 4 $AB73 compares what was typed (`$0687`) with the 15 words at $ABB5. The letters count row by row, 12 in a row (あ = 00, か = 0C); 48 = end.
- $AB9E: `$0660` (the stage) = number of the word - 1, and the eight bytes `$0661`-`$0668` = 27, `$0669`-`$0670` = 0F.

### Seen in MesenCE

`$0660` = 02 after はるぼうさ and 08 after はるぼうく, with two different maps.
